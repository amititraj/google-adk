# 🚀 AI Blog Creator

An intelligent multi-agent system that generates professional blog content for LinkedIn and Medium simultaneously using Google ADK (Agent Development Kit) and GitHub's GPT-4o model.

## 📋 Project Overview

This application leverages AI agents to:
- **Research** topics using web search tools
- **Generate** comprehensive blog posts
- **Create** platform-specific content (LinkedIn posts and Medium articles)
- **Orchestrate** multiple agents in parallel and sequential workflows

## 🏗️ Project Structure

```
blog_generator_agent/
├── app.py                          # Streamlit web interface
├── agent.py                        # Main agent orchestration logic
├── requirements.txt                # Python dependencies
├── .env                            # Environment variables (see below)
├── .gitignore                      # Git ignore file
├── README.md                       # This file
│
├── agents/                         # Agent definitions
│   ├── __init__.py
│   ├── content_generator_agent.py  # Blog research & generation agent
│   ├── linkedin_llm_agent.py       # LinkedIn post specialist
│   ├── medium_llm_agent.py         # Medium article specialist
│   ├── final_blog_agent.py         # Final output formatter
│   │
│   ├── llm_model/                  # LLM configuration
│   │   ├── __init__.py
│   │   └── llm_model_def.py        # GitHub GPT-4o model setup
│   │
│   └── models/                     # Data models
│       ├── __init__.py
│       └── blog_model.py           # BlogModel Pydantic schema
│
├── utility/                        # Utility modules
│   ├── __init__.py
│   └── logging.py                  # Loguru configuration
│
├── log/                            # Application logs directory
│   └── application.log             # Runtime logs
│
└── __pycache__/                    # Python cache (auto-generated)
```

## 📄 File Descriptions

### Root Level Files

| File | Purpose |
|------|---------|
| **app.py** | Streamlit frontend - User interface for blog generation with real-time feedback |
| **agent.py** | Core orchestration logic defining `BlogFlowAgent` that coordinates all sub-agents |
| **requirements.txt** | All Python package dependencies |
| **.env** | Environment variables (API keys, credentials) |

### `/agents` Directory

| File | Purpose |
|------|---------|
| **content_generator_agent.py** | Creates initial blog post using web search (SerperDevTool) and LLM |
| **linkedin_llm_agent.py** | Generates concise, professional LinkedIn posts from blog content |
| **medium_llm_agent.py** | Generates detailed Medium articles from blog content |
| **final_blog_agent.py** | Formats final output into structured BlogModel schema |

### `/agents/llm_model` Directory

| File | Purpose |
|------|---------|
| **llm_model_def.py** | Configures GitHub's GPT-4o model with API credentials |

### `/agents/models` Directory

| File | Purpose |
|------|---------|
| **blog_model.py** | Pydantic `BlogModel` schema defining output structure (linkedin_post, medium_post) |

### `/utility` Directory

| File | Purpose |
|------|---------|
| **logging.py** | Loguru logger setup with rotation, retention, and formatting |

## 🔧 Environment Variables (.env)

Create a `.env` file in the root directory with the following variables:

```env
# GitHub Models API
GITHUB_API_KEY=your_github_api_key_here

# Google API (for Google ADK)
GOOGLE_API_KEY=your_google_api_key_here

# SerperDev API (for web search)
SERPER_API_KEY=your_serper_api_key_here
```

## 📦 Dependencies

Key packages (see `requirements.txt`):
- `streamlit` - Web interface
- `google-adk` - Agent Development Kit
- `google-genai` - Google AI integration
- `pydantic` - Data validation
- `loguru` - Advanced logging
- `python-dotenv` - Environment variable management
- `crewai-tools` - Web search tool
- `SerperDevTool` - Search functionality

## 🚀 Getting Started

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/blog_generator_agent.git
cd blog_generator_agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with API keys
cp .env.example .env
# Edit .env and add your API keys
```

### Running the Application
# Start the Streamlit app
streamlit run app.py
```

The application will open at `http://localhost:8501`

## 🔄 Workflow

```
User Input (Topic)
    ↓
[Content Generator Agent]
├── Search web for latest information
└── Generate comprehensive blog post
    ↓
[Parallel Agents] (Simultaneous execution)
├── LinkedIn Agent → Short, professional post
└── Medium Agent → Detailed, structured article
    ↓
[Final Blog Agent]
└── Format output into BlogModel schema
    ↓
Display to User
```

## 📊 Agent Architecture

The system uses Google ADK's agent framework:

- **Sequential Agent**: Orchestrates content generation → transformation pipeline
- **Parallel Agent**: Generates LinkedIn and Medium content simultaneously
- **LLM Agents**: Individual specialized agents for specific tasks

## 📝 Logging

Application logs are stored in `log/application.log` with:
- **Rotation**: Every 10 MB
- **Retention**: 7 days
- **Format**: `YYYY-MM-DD HH:mm:ss | LEVEL | message`

## 🔗 Resources

- [Google ADK Documentation](https://ai.google.dev/adk)
- [Streamlit Docs](https://docs.streamlit.io/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [SerperDev API](https://serper.dev/api)

## 🎬 Demo

- **Location:** `demo/` folder at the repository root contains a short video walkthrough (e.g. `demo/demo.mp4`) demonstrating how the application works and how to run the Streamlit UI.
- **How to view:** Open the video file with your preferred media player or play it in a browser/IDE that supports MP4 playback.