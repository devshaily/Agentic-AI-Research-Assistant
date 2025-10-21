\import gradio as gr
from tools.search_tools import arxiv_search_tool
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_report(topic):
    # Step 1: Search relevant papers
    papers = arxiv_search_tool(topic, max_results=5, categories=["cs.LG", "stat.ML", "physics.ao-ph"])

    # Step 2: Summarize search results
    if not papers:
        summary = " No relevant papers found. Try another topic or broader keywords."
    else:
        summary = f"### Top Papers for **{topic}**:\n"
        for p in papers:
            summary += f"- **{p['title']}** ({p['year']}) — {', '.join(p['authors'][:3])} et al.\n"
            summary += f"  [Read more ↗]({p['url']})\n\n"

    # Step 3: Ask GPT to write an integrated summary/essay
    gpt_prompt = f"""
    You are a research assistant. Using the following paper titles and abstracts, 
    write a structured research summary about "{topic}".
    The summary should have:
    - Introduction
    - Current research trends
    - Applications or findings
    - Conclusion

    Include brief references to the papers where relevant.

    Papers:
    {papers}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": gpt_prompt}],
            temperature=0.7,
            max_tokens=1000
        )
        report = response.choices[0].message.content
    except Exception as e:
        report = f" Error generating report: {e}"

    return summary, report


with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("## 🤖 AI Research Assistant\nEnter a topic to explore current research and generate a summary report.")
    topic = gr.Textbox(label="Research Topic", placeholder="e.g., Machine learning in climate science")
    btn = gr.Button("Generate Report")
    with gr.Row():
        output1 = gr.Markdown(label="Search Results")
        output2 = gr.Markdown(label="Research Summary")
    btn.click(fn=generate_report, inputs=topic, outputs=[output1, output2])

demo.launch(share=True)
