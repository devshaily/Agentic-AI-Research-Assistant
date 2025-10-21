"""
Writer agent - generates draft content.
"""

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

CLIENT = OpenAI()

def generate_draft(topic, model="gpt-4o"):
    """
    Generate a draft essay on the given topic.
    
    Args:
        topic: The essay topic
        model: Which model to use
        
    Returns:
        Draft text as string
    """
    
    prompt = f"""
    Write a comprehensive essay on the topic: "{topic}"
    
    Your essay should include:
    - A clear introduction with a thesis statement
    - Several well-developed body paragraphs with supporting arguments
    - A conclusion that summarizes the main points
    - Proper essay structure and flow
    
    Write a complete, well-reasoned essay that addresses the topic thoroughly.
    """
    
    response = CLIENT.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=1.0,
    )
    
    return response.choices[0].message.content