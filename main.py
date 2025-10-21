"""
Main entry point for the AI Research Assistant.
Simple CLI to run different workflows.
"""

import argparse
from workflows.reflection import run_reflection_workflow
from workflows.orchestrator import run_multi_agent_workflow
from agents.researcher import generate_research_report, reflect_and_improve, convert_to_html


def main():
    parser = argparse.ArgumentParser(description='AI Research Assistant')
    parser.add_argument('--mode', type=str, required=True, 
                       choices=['reflection', 'research', 'multi-agent'],
                       help='Which workflow to run')
    parser.add_argument('--query', type=str, required=True,
                       help='Your research query or essay topic')
    parser.add_argument('--output', type=str, default='output.md',
                       help='Output file name')
    parser.add_argument('--format', type=str, default='markdown',
                       choices=['markdown', 'html'],
                       help='Output format')
    
    args = parser.parse_args()
    
    print(f"\n🤖 AI Research Assistant")
    print(f"Mode: {args.mode}")
    print(f"Query: {args.query}\n")
    
    if args.mode == 'reflection':
        # Run reflection workflow
        result = run_reflection_workflow(args.query)
        
        output = f"""# Reflection Workflow Results

## Original Draft
{result['draft']}

## Feedback
{result['feedback']}

## Revised Version
{result['revised']}
"""
        
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        
        print(f" Results saved to {args.output}")
    
    elif args.mode == 'research':
        # Run research workflow
        print(" Generating research report...")
        report = generate_research_report(args.query)
        
        print("\n Reflecting and improving...")
        improved = reflect_and_improve(report)
        
        final_report = improved['revised_report']
        
        if args.format == 'html':
            print("\n Converting to HTML...")
            final_report = convert_to_html(final_report)
            if not args.output.endswith('.html'):
                args.output = args.output.replace('.md', '.html')
        
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(final_report)
        
        print(f" Report saved to {args.output}")
    
    elif args.mode == 'multi-agent':
        # Run multi-agent workflow
        history = run_multi_agent_workflow(args.query, max_steps=4)
        
        # Get final output
        if history:
            final_output = history[-1][2]  # Last output
            
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(final_output)
            
            print(f"\n Final report saved to {args.output}")
        else:
            print(" No output generated")


if __name__ == "__main__":
    main();