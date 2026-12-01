# 🔬 Research Agent

An AI research assistant that takes a question, searches the web and academic papers, and writes a structured report. It uses a LangGraph agent powered by an LLM on [Groq](https://groq.com), web search through [Tavily](https://tavily.com), and paper search through [arXiv](https://arxiv.org), and can be used from the command line or a Streamlit web interface.

## Features

- **Autonomous web research**: the agent plans its searches, gathers sources, and synthesizes an answer.
- **Academic paper search**: an arXiv tool lets the agent find and summarize recent preprints (no API key required).
- **Two interfaces**: an interactive CLI (`main.py`) and a Streamlit web app (`streamlit_app.py`).
- **Saved reports**: CLI reports are written to `reports/` as Markdown files; the web app offers a download button.
- **Configurable**: model, temperature, token limit, and step limit are set in one file.
- **Secrets kept out of code**: API keys are loaded from a `.env` file.

## Tech stack

| Component | Purpose |
|-----------|---------|
| [LangChain](https://python.langchain.com) / [LangGraph](https://langchain-ai.github.io/langgraph/) | Agent framework and orchestration |
| [Groq](https://console.groq.com) (`openai/gpt-oss-120b` by default) | LLM inference |
| [Tavily](https://tavily.com) | Web search API |
| [arXiv](https://info.arxiv.org/help/api/index.html) | Academic paper search (free, no key) |
| [Streamlit](https://streamlit.io) | Web interface |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Environment variable loading |

## Project structure

```
research-agent/
├── .env                 # API keys (never commit this)
├── .gitignore
├── README.md
├── requirements.txt
├── main.py              # CLI entry point
├── streamlit_app.py     # Web UI
├── reports/             # Saved reports (created automatically)
└── src/
    ├── agent.py         # Agent construction and run_research()
    ├── config.py        # Settings and environment loading
    ├── llm.py           # LLM client setup
    └── tools.py         # Tavily web search and arXiv paper search tools
```

## Getting started

### Prerequisites

- Python 3.10 or newer
- A [Groq API key](https://console.groq.com)
- A [Tavily API key](https://tavily.com)

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd research-agent
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt` yet, create one with:

```
langchain
langchain-community
langchain-groq
langgraph
tavily-python
arxiv
python-dotenv
streamlit
```

### 4. Configure your API keys

Create a file named `.env` in the project root:

```
GROQ_API_KEY=your_groq_key_here
TAVILY_API_KEY=your_tavily_key_here
```

Rules for the file: no quotes, no spaces around `=`, and the name must be exactly as shown. Make sure it is saved as `.env` and not `.env.txt`.

## Usage

Run all commands from the project root.

### Command line

```bash
# Interactive mode
python main.py

# One-shot mode
python main.py "What is the FDA and what does it regulate?"
```

Type `exit` to quit interactive mode. Each report is printed and saved to `reports/`.

### Web app

```bash
streamlit run streamlit_app.py
```

Then open <http://localhost:8501>. Enter a question, click **Research**, and download the report as Markdown if you like.

## Configuration

Settings live in `src/config.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| `llm_model` | `openai/gpt-oss-120b` | Groq model name. Can be overridden with a `llm_model` variable in `.env`. |
| `Max_tokens` | `4096` | Maximum tokens per model response. |
| `Max_steps` | `20` | Agent step limit, applied as LangGraph's `recursion_limit`. Each tool call uses about two steps, so raise this for deeper research. |
| `Temperature` | `0.1` | Lower values give more consistent, factual output. |



## Roadmap

- [ ] Source citations with links in each report
- [ ] Export reports to PDF
- [ ] Streaming progress updates in the web UI
- [ ] Conversation memory for follow-up questions

## License

Add your license here (for example, MIT).
