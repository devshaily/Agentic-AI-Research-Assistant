#  AI Research Assistant

> Autonomous multi-agent system for research, writing, and iterative refinement

An intelligent research assistant that autonomously plans, researches, writes, and refines comprehensive reports. The system uses specialized AI agents that collaborate through tool-calling APIs to gather information from academic databases (arXiv), web search (Tavily), and encyclopedic sources (Wikipedia).

##  Features

- ** Autonomous Planning**: Self-generates research workflows based on query complexity
- ** Multi-Source Research**: Integrates arXiv, Tavily, and Wikipedia APIs
- ** Iterative Refinement**: Self-critiques and improves outputs through reflection loops
- ** Flexible Output**: Generates reports in Markdown and HTML formats
- ** Three Workflow Modes**: Reflection, Research, and Multi-Agent orchestration

##  Architecture
```
User Query → Planner → Research Agent → Writer Agent → Editor Agent → Final Report
                ↓            ↓
            Task Plan    Tool Calls (arXiv, Tavily, Wikipedia)
```

##  Quick Start

### Prerequisites

- Python 3.11+
- OpenAI API key
- Tavily API key (for web search)

### Installation
```bash
# Clone repository
git clone https://github.com/yourusername/agentic-research-assistant.git
cd agentic-research-assistant

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys
```

### Usage

#### Reflection Mode (Draft → Critique → Revise)
```bash
python main.py --mode reflection --query "Benefits of AI" --output test1.md
```

#### Research Mode (Multi-source research with tools)
```bash
python main.py --mode research --query "Machine learning in climate science" --output examples/sample_climate_research.md
```

#### Multi-Agent Mode (Full autonomous workflow)
```bash
python main.py --mode multi-agent --query "Quantum computing applications" --output full_report.md
```

#### HTML Output
```bash
python main.py --mode research --query "AI ethics" --output report.html --format html
```

##  How It Works

### Reflection Workflow
1. **Writer Agent** generates initial draft
2. **Editor Agent** provides critical feedback
3. **Writer Agent** revises based on feedback

### Research Workflow
1. **Research Agent** searches multiple sources (arXiv, web, Wikipedia)
2. System gathers and synthesizes information
3. **Editor Agent** reflects and improves the report
4. Optional HTML conversion

### Multi-Agent Workflow
1. **Planner Agent** creates step-by-step research plan
2. **Orchestrator** delegates tasks to appropriate agents
3. Agents execute tasks with context from previous steps
4. Final report compiled from all outputs

##  Sample Outputs

- [Climate Research Report](examples/sample_climate_research.md) - Demonstrates research workflow with citations
- More examples/updates coming soon!

##  Tech Stack

**Core**
- Python 3.11+
- OpenAI GPT-4 (via OpenAI SDK and aisuite)

**Search & Research**
- arXiv API (academic papers)
- Tavily API (web search)
- Wikipedia API (encyclopedic data)

**Output Processing**
- ReportLab (PDF generation)
- Custom HTML templates

##  Project Structure
```
agentic-research-assistant/
├── agents/              # Specialized AI agents
│   ├── planner.py       # Creates research plans
│   ├── researcher.py    # Gathers information using tools
│   ├── writer.py        # Generates content
│   └── editor.py        # Reflects and refines
├── tools/               # Search and output tools
│   ├── search_tools.py  # arXiv, Tavily, Wikipedia
│   └── output_tools.py  # PDF/HTML generation
├── workflows/           # Orchestration logic
│   ├── reflection.py    # Draft-critique-revise loop
│   └── orchestrator.py  # Multi-agent coordination
├── main.py              # CLI interface
├── utils.py             # Helper functions
└── examples/            # Sample outputs
```

##  Configuration

Create a `.env` file with your API keys:
```bash
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...
```

##  Docker Support
```bash
# Build image
docker build -t research-assistant .

# Run container
docker run --env-file .env research-assistant
```

##  Use Cases

- **Academic Research**: Gather and synthesize information from multiple sources
- **Content Creation**: Generate well-researched articles and reports
- **Technical Writing**: Create documentation with proper citations
- **Business Intelligence**: Research market trends and compile insights

##  Roadmap

- [ ] Add caching for repeated queries
- [ ] Support for custom search sources
- [ ] Streamlit web interface
- [ ] Export to PDF with formatting
- [ ] Multi-language support

##  License

MIT License - feel free to use and modify

##  Acknowledgments

Built while exploring agentic AI patterns and production LLM workflows. Inspired by research in multi-agent collaboration and autonomous reasoning systems.

##  Contact

**Shaily Bajpai**
- 🔗 [LinkedIn](https://linkedin.com/in/shaily-bajpai-681157b6/)
- 📧 [Email](mailto:shaily.bajpai19@gmail.com)
- 💻 [GitHub](https://github.com/devshaily)

---

⭐ **Star this repo** if you find it useful!