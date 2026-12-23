
# AI Research Agent 🔬

A single-agent AI research assistant built using
CrewAI, Groq GPT-OSS-120B, DuckDuckGo and Streamlit.

## Features

- AI-powered research
- Free DuckDuckGo web search
- Single CrewAI research agent
- Automated research report generation
- Markdown report download
- Streamlit web interface

## Technologies

- Python 3.12
- CrewAI
- Groq
- GPT-OSS-120B
- DuckDuckGo
- Streamlit

## Project Structure

```text
ai-research-agent/
├── app.py
├── research_agent.py
├── tools.py
├── requirements.txt
├── .gitignore
├── README.md
└── .streamlit/
    └── secrets.toml.example
```

## API Configuration

Add your Groq API key to Streamlit secrets:

```toml
GROQ_API_KEY = "your_api_key"
```

## Deployment

Deploy the GitHub repository using
Streamlit Community Cloud.

## License

MIT License
