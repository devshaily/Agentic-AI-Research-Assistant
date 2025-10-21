"""
Editor agent - reflects on and critiques drafts.
"""

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
CLIENT = OpenAI()

def reflect_on_draft(draft, model="gpt-4o-mini"):
    """
    Provide constructive feedback on a draft.
    
    Args:
        draft: The essay text to reflect on
        model: Which model to use
        
    Returns:
        Feedback as string
    """
    
    prompt = f"""
    Please provide constructive feedback on the following essay draft. 
    Analyze it critically but helpfully, focusing on:
    
    - Structure and organization: Is the essay well-organized with clear introduction, body, and conclusion?
    - Clarity and coherence: Are the arguments presented clearly and logically?
    - Strength of argument: Are the supporting points convincing and well-developed?
    - Writing style: Is the language appropriate and effective?
    - Areas for improvement: What specific changes would make this essay stronger?
    
    Provide your feedback in paragraph form, offering specific, actionable suggestions.
    
    Here is the essay draft:
    {draft}
    """
    
    response = CLIENT.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=1.0,
    )
    
    return response.choices[0].message.content


def revise_draft(original_draft, reflection, model="gpt-4o"):
    """
    Revise a draft based on feedback.
    
    Args:
        original_draft: The original essay
        reflection: Feedback to incorporate
        model: Which model to use
        
    Returns:
        Revised essay as string
    """
    
    prompt = f"""
    Please revise the following essay draft based on the provided feedback.
    
    Original essay draft:
    {original_draft}
    
    Feedback for improvement:
    {reflection}
    
    Instructions for revision:
    - Address all the issues mentioned in the feedback
    - Improve clarity, coherence, and argument strength
    - Maintain the core message while enhancing the writing
    - Ensure the revised essay flows well and is well-structured
    
    Provide only the revised essay without any additional commentary or explanations.
    """
    
    response = CLIENT.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=1.0,
    )
    
    return response.choices[0].message.content