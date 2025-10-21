"""
Multi-agent orchestrator - coordinates multiple agents.
"""

import json
import re
from aisuite import Client
from agents.planner import create_plan
from agents.researcher import generate_research_report
from agents.writer import generate_draft
from agents.editor import reflect_on_draft, revise_draft

CLIENT = Client()


def clean_json_block(raw):
    """Remove markdown code blocks from JSON."""
    raw = raw.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\n?", "", raw)
        raw = re.sub(r"\n?```$", "", raw)
    return raw.strip()


def run_multi_agent_workflow(topic, model="openai:gpt-4o", max_steps=4):
    """
    Run complete multi-agent workflow.
    
    Args:
        topic: Research topic
        model: Model to use
        max_steps: Maximum number of steps to execute
        
    Returns:
        List of (step, agent, output) tuples
    """
    # Get plan
    print(" Creating research plan...")
    plan_steps = create_plan(topic)
    plan_steps = plan_steps[:max_steps]
    print(f"Plan created with {len(plan_steps)} steps\n")
    
    history = []
    
    # Agent registry
    agent_functions = {
        "research_agent": generate_research_report,
        "writer_agent": generate_draft,
        "editor_agent": reflect_on_draft,
    }
    
    for i, step in enumerate(plan_steps):
        print(f"\n{'='*50}")
        print(f"Step {i+1}: {step}")
        print('='*50)
        
        # Decide which agent to use
        agent_prompt = f"""
        You are an execution manager for a multi-agent research team.

        Given the following instruction, identify which agent should perform it and extract the clean task.

        Return only a valid JSON object with two keys:
        - "agent": one of ["research_agent", "editor_agent", "writer_agent"]
        - "task": a string with the instruction

        Only respond with valid JSON. Do not include explanations.

        Instruction: "{step}"
        """
        
        response = CLIENT.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": agent_prompt}],
            temperature=0,
        )
        
        raw_content = response.choices[0].message.content
        cleaned_json = clean_json_block(raw_content)
        
        try:
            agent_info = json.loads(cleaned_json)
        except:
            print(f" Could not parse agent decision, skipping step")
            continue
        
        agent_name = agent_info["agent"]
        task = agent_info["task"]
        
        # Build context from previous steps
        context = "\n".join([
            f"Step {j+1} by {a}:\n{r[:200]}..." 
            for j, (s, a, r) in enumerate(history)
        ])
        
        enriched_task = f"""
        Context from previous steps:
        {context}

        Your task: {task}
        """
        
        print(f" Using agent: {agent_name}")
        
        # Execute agent
        if agent_name in agent_functions:
            try:
                output = agent_functions[agent_name](enriched_task if context else task)
                history.append((step, agent_name, output))
                print(f" Output preview: {output[:200]}...")
            except Exception as e:
                print(f" Error: {e}")
                output = f"Error executing {agent_name}: {e}"
                history.append((step, agent_name, output))
        else:
            print(f" Unknown agent: {agent_name}")
            history.append((step, agent_name, f"Unknown agent: {agent_name}"))
    
    return history