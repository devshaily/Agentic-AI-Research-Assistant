"""
Research agent - gathers information using search tools.
"""

import json
from openai import OpenAI
from dotenv import load_dotenv
from tools.search_tools import arxiv_search_tool, tavily_search_tool, wikipedia_search_tool

load_dotenv()
CLIENT = OpenAI()

# Tool mapping
TOOL_MAPPING = {
    "arxiv_search_tool": arxiv_search_tool,
    "tavily_search_tool": tavily_search_tool,
    "wikipedia_search_tool": wikipedia_search_tool,
}

# Tool definitions for OpenAI
ARXIV_TOOL_DEF = {
    "type": "function",
    "function": {
        "name": "arxiv_search_tool",
        "description": "Search arXiv for academic papers",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
                "max_results": {"type": "integer", "description": "Max results", "default": 5}
            },
            "required": ["query"]
        }
    }
}

TAVILY_TOOL_DEF = {
    "type": "function",
    "function": {
        "name": "tavily_search_tool",
        "description": "Search the web using Tavily",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
                "max_results": {"type": "integer", "description": "Max results", "default": 5}
            },
            "required": ["query"]
        }
    }
}

WIKIPEDIA_TOOL_DEF = {
    "type": "function",
    "function": {
        "name": "wikipedia_search_tool",
        "description": "Search Wikipedia",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"},
                "max_results": {"type": "integer", "description": "Max results", "default": 3}
            },
            "required": ["query"]
        }
    }
}


def generate_research_report(prompt, model="gpt-4o"):
    """
    Generate a research report using search tools.
    
    Args:
        prompt: The research query
        model: OpenAI model to use
        
    Returns:
        Final research report as string
    """
    messages = [
        {
            "role": "system",
            "content": (
                "You are a research assistant that can search the web and arXiv to write detailed, "
                "accurate, and properly sourced research reports.\n\n"
                " Use tools when appropriate (e.g., to find scientific papers or web content).\n"
                " Cite sources whenever relevant. Do NOT omit citations for brevity.\n"
                " When possible, include full URLs (arXiv links, web sources, etc.).\n"
                " Use an academic tone, organize output into clearly labeled sections, and include "
                "inline citations or footnotes as needed.\n"
                " Do not include placeholder text such as '(citation needed)' or '(citations omitted)'."
            )
        },
        {"role": "user", "content": prompt}
    ]
    
    tools = [ARXIV_TOOL_DEF, TAVILY_TOOL_DEF, WIKIPEDIA_TOOL_DEF]
    max_turns = 10
    
    for _ in range(max_turns):
        response = CLIENT.chat.completions.create(
            model=model,
            messages=messages,
            tools=tools,
            tool_choice="auto",
            temperature=1,
        )
        
        msg = response.choices[0].message
        messages.append(msg)
        
        # Stop when no more tool calls
        if not msg.tool_calls:
            final_text = msg.content
            print(" Research complete")
            break
        
        # Execute tool calls
        for call in msg.tool_calls:
            tool_name = call.function.name
            args = json.loads(call.function.arguments)
            print(f" Using {tool_name}({args})")
            
            try:
                tool_func = TOOL_MAPPING[tool_name]
                result = tool_func(**args)
            except Exception as e:
                result = {"error": str(e)}
            
            # Add tool result to messages
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "name": tool_name,
                "content": json.dumps(result)
            })
    
    return final_text


def reflect_and_improve(report, model="gpt-4o-mini"):
    """
    Reflect on research report and create improved version.
    
    Args:
        report: The original report text
        model: Model to use
        
    Returns:
        Dict with 'reflection' and 'revised_report'
    """
    user_prompt = f"""
    Please analyze the following research report and provide both a structured reflection and a revised version.
    
    Your output must be ONLY valid JSON with this exact structure:
    {{
        "reflection": "Your structured reflection covering strengths, limitations, suggestions, and opportunities",
        "revised_report": "The complete improved version of the research report"
    }}
    
    Reflection should cover:
    - Strengths: What aspects are well done
    - Limitations: What could be improved  
    - Suggestions: Specific recommendations
    - Opportunities: Areas for further development
    
    Here is the original report:
    {report}
    """
    
    response = CLIENT.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are an academic reviewer and editor."},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.3
    )
    
    llm_output = response.choices[0].message.content.strip()
    
    try:
        data = json.loads(llm_output)
        return {
            "reflection": data.get("reflection", "").strip(),
            "revised_report": data.get("revised_report", "").strip(),
        }
    except:
        return {"reflection": "Could not parse reflection", "revised_report": report}


def convert_to_html(report, model="gpt-4o"):
    """
    Convert report to HTML format.
    
    Args:
        report: Plain text report
        model: Model to use
        
    Returns:
        HTML string
    """
    user_prompt = f"""
    Convert the following research report into a clean, well-structured HTML document.
    
    Requirements:
    - Use proper HTML structure with <html>, <head>, <title>, and <body> tags
    - Include appropriate heading tags (<h1>, <h2>, etc.)
    - Use <p> tags for paragraphs
    - Make URLs clickable with <a> links
    - Include basic CSS styling for readability
    - Ensure valid HTML
    
    Return ONLY the HTML code without any additional commentary.
    
    Here is the research report:
    {report}
    """
    
    response = CLIENT.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You convert plaintext reports into full clean HTML documents."},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.5
    )
    
    return response.choices[0].message.content.strip()