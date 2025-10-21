"""
Reflection workflow - draft, critique, revise cycle.
"""

from agents.writer import generate_draft
from agents.editor import reflect_on_draft, revise_draft


def run_reflection_workflow(topic):
    """
    Run a complete reflection workflow: draft → reflect → revise.
    
    Args:
        topic: The essay topic
        
    Returns:
        Dict with 'draft', 'feedback', and 'revised'
    """
    print(" Step 1: Generating draft...")
    draft = generate_draft(topic)
    print(f"Draft generated ({len(draft)} chars)\n")
    
    print(" Step 2: Reflecting on draft...")
    feedback = reflect_on_draft(draft)
    print(f"Feedback generated ({len(feedback)} chars)\n")
    
    print(" Step 3: Revising draft...")
    revised = revise_draft(draft, feedback)
    print(f"Revision complete ({len(revised)} chars)\n")
    
    return {
        "draft": draft,
        "feedback": feedback,
        "revised": revised
    }