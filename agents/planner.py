"""
Planner agent - creates research plans.
"""

import ast
from aisuite import Client
from dotenv import load_dotenv

load_dotenv()
CLIENT = Client()


def create_plan(topic, model="openai:gpt-4o-mini"):
    """
    Generate a research plan for the given topic.
    
    Args:
        topic: The research topic
        model: Model to use
        
    Returns:
        List of steps (strings)
    """
    user_prompt = f"""
    You are a planning agent responsible for organizing a research workflow with multiple intelligent agents.

     Available agents:
    - A research agent who can search the web, Wikipedia, and arXiv.
    - A writer agent who can draft research summaries.
    - An editor agent who can reflect and revise the drafts.

     Your job is to write a clear, step-by-step research plan **as a valid Python list**, where each step is a string.
    Each step should be atomic, executable, and must rely only on the capabilities of the above agents.

     DO NOT include irrelevant tasks like "create CSV", "set up a repo", "install packages", etc.
     DO include real research-related tasks (e.g., search, summarize, draft, revise).
     DO assume tool use is available.
     DO NOT include explanation text — return ONLY the Python list.
     The final step should be to generate a Markdown document containing the complete research report.

    Topic: "{topic}"
    """
    
    messages = [{"role": "user", "content": user_prompt}]
    
    response = CLIENT.chat.completions.create(
        model=model,
        messages=messages,
        temperature=1,
    )
    
    steps_str = response.choices[0].message.content.strip()

    if steps_str.startswith("```"):
        steps_str = steps_str.strip("`")
        steps_str = steps_str.replace("python", "").replace("json", "").strip()
        # extract only the content inside backticks if multiple fences
        if "```" in steps_str:
            steps_str = steps_str.split("```")[0].strip()
    
    #print("🪶 Parsed plan raw output:\n", steps_str)
    
    steps = ast.literal_eval(steps_str)

    
    return steps