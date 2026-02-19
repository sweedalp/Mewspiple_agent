# Multi-Agent News Pipeline

![Assignment 2](https://img.shields.io/badge/Assignment-2-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![React](https://img.shields.io/badge/React-18-61dafb)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-CSS-38bdf8)
![Flask](https://img.shields.io/badge/Flask-API-000000)
![Azure OpenAI](https://img.shields.io/badge/Azure-OpenAI-orange)

A real-world example of **task decomposition** where a single agent cannot handle everything reliably. Complex workflows require specialized capabilities distributed across multiple agents.

**Now with a beautiful React + Tailwind CSS web interface!** 🎨

## 📋 Overview

This project demonstrates **end-to-end GenAI engineering**—not isolated techniques, but a complete system that shows how real enterprise AI applications are architected, built, and maintained in production environments.

### Key Concepts

- **Task Decomposition**: Breaking down complex journalism workflows into manageable, specialized subtasks
- **Specialized Skills**: Different skills require different agents, each optimized for specific capabilities
- **Coordinated Output**: Agents work together to produce cohesive, high-quality final deliverables

## 🤖 Agent Roles

### 1. Research Agent 🔍
**Responsibility**: Gathers raw information from multiple sources, verifies facts, and collects relevant data points

- Comprehensive information gathering
- Multiple perspectives and angles
- Fact verification and credibility checking
- Source identification

### 2. Summarizer Agent 📊
**Responsibility**: Condenses information, filters noise, and identifies the most important elements of the story

- Information condensation
- Noise filtering
- Priority identification
- Story structure planning

### 3. Reporter Agent ✍️
**Responsibility**: Produces the final narrative with proper structure, tone, and journalistic standards

- Professional article writing
- Journalistic standards compliance
- Proper structure (inverted pyramid)
- Publication-ready output

**Each agent has a clear separation of responsibility**, ensuring focused execution and easier debugging when issues arise.

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Main Entry Point                      │
│                      (main.py)                          │
└─────────────────┬───────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────┐
│                  Orchestrator                            │
│          (Coordinates agent workflow)                    │
└────┬──────────────────┬─────────────────┬───────────────┘
     │                  │                 │
     ▼                  ▼                 ▼
┌─────────┐      ┌─────────────┐   ┌──────────┐
│Research │ ───> │ Summarizer  │──>│ Reporter │
│ Agent   │      │    Agent    │   │  Agent   │
└─────────┘      └─────────────┘   └──────────┘
     │                  │                 │
     └──────────────────┴─────────────────┘
                        │
                        ▼
            ┌────────────────────────┐
            │   Memory System        │
            │ (Shared Context)       │
            └────────────────────────┘
                        │
                        ▼
            ┌────────────────────────┐
            │  Monitoring System     │
            │ (Logging & Metrics)    │
            └────────────────────────┘
```

## 🔧 Integration Components

### Memory System 🧠
**System design challenge**: Shared memory and context management across agents
- Stores intermediate results
- Maintains pipeline state
- Enables agent communication

### Monitoring System 📈
**Trust foundation**: Comprehensive logging and performance tracking
- Color-coded console output
- Execution metrics
- Error tracking and debugging

### Cross-Platform ☁️
**Portability requirement**: Built with cross-platform compatibility
- Works on Windows, Linux, macOS
- Azure OpenAI integration
- Configurable environment variables

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher (for web interface)
- Azure OpenAI API access
- pip and npm (package managers)

### Installation

1. **Clone or download the project**

2. **Install Python dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Install Frontend dependencies**
   ```powershell
   cd frontend
   npm install
   cd ..
   ```

4. **Configure environment variables**
   
   Your `.env` file is already configured with Azure credentials.

### Usage

#### 🌐 Web Interface (Recommended)

**Quick Start:**
```powershell
.\run.ps1
```

This will:
- ✅ Check all dependencies
- 🚀 Start the Flask backend (Port 5000)
- ⚛️ Start the React frontend (Port 3000)
- 🌐 Open your browser automatically

Then navigate to: **http://localhost:3000**

**Manual Start:**
```powershell
# Terminal 1 - Start Backend
python app.py

# Terminal 2 - Start Frontend
cd frontend
npm start
```

#### 💻 Command Line Interface

**Basic Usage (Interactive)**
```powershell
python main.py
```
The system will prompt you to enter a news topic.

**With Command Line Arguments**
```powershell
python main.py --topic "Recent advances in AI technology"
```

**Advanced Options**
```powershell
# Don't save article to file
python main.py --topic "Climate change" --no-save

# Enable debug logging
python main.py --topic "Space exploration" --debug
```

### Programmatic Usage

You can also import and use the system programmatically:

```python
from orchestrator import NewsOrchestrator
from config import Config

# Validate configuration
Config.validate()

# Create orchestrator
orchestrator = NewsOrchestrator()

# Run pipeline
result = orchestrator.run_pipeline("Your news topic here")

# Access results
if result["success"]:
    print(result["final_article"])
```

## 🌐 Web Interface

The web interface provides an intuitive way to interact with the multi-agent pipeline:

### Features

1. **Topic Input**
   - Enter custom news topics
   - Quick-select example topics
   - Character counter and validation

2. **Real-Time Agent Visualization**
   - See each agent's progress in real-time
   - Animated progress bars
   - Status messages from each agent
   - Pipeline flow diagram

3. **Article Display**
   - Beautiful article formatting
   - Metrics dashboard (execution time, word count)
   - Copy to clipboard functionality
   - Download as text file

4. **Article History**
   - View all previously generated articles
   - Quick preview in modal
   - Download historical articles
   - Organized by date

### API Endpoints

The Flask backend exposes these REST APIs:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/health` | GET | Health check and system status |
| `/api/config` | GET | Configuration validation |
| `/api/pipeline/run` | POST | Start new pipeline execution |
| `/api/pipeline/<id>/status` | GET | Get real-time status updates |
| `/api/pipeline/<id>` | GET | Get final pipeline result |
| `/api/articles` | GET | List all generated articles |
| `/api/articles/<filename>` | GET | Get specific article content |

### Example API Usage

```bash
# Start a pipeline
curl -X POST http://localhost:5000/api/pipeline/run \
  -H "Content-Type: application/json" \
  -d '{"topic": "AI in Healthcare"}'

# Check status
curl http://localhost:5000/api/pipeline/<pipeline_id>/status

# Get result
curl http://localhost:5000/api/pipeline/<pipeline_id>
```

## 📁 Project Structure

```
Mewspiple_agent/
├── Backend (Python/Flask)
│   ├── main.py                 # CLI entry point
│   ├── app.py                  # Flask API server
│   ├── config.py              # Configuration management
│   ├── memory.py              # Memory system
│   ├── monitoring.py          # Monitoring and logging
│   ├── orchestrator.py        # Agent orchestration
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment variables
│   └── agents/               # Agent implementations
│       ├── base_agent.py     # Base agent class
│       ├── research_agent.py # Research agent
│       ├── summarizer_agent.py # Summarizer agent
│       └── reporter_agent.py # Reporter agent
│
├── Frontend (React/Tailwind)
│   ├── public/
│   │   └── index.html        # HTML template
│   ├── src/
│   │   ├── components/       # React components
│   │   │   ├── Header.js
│   │   │   ├── TopicInput.js
│   │   │   ├── StatusBar.js
│   │   │   ├── AgentPipeline.js
│   │   │   ├── ArticleDisplay.js
│   │   │   └── ArticleHistory.js
│   │   ├── services/
│   │   │   └── api.js        # API client
│   │   ├── App.js            # Main app
│   │   ├── index.js          # Entry point
│   │   └── index.css         # Global styles
│   ├── package.json          # Node dependencies
│   ├── tailwind.config.js    # Tailwind config
│   └── README.md             # Frontend docs
│
├── Scripts
│   ├─Beautiful Web Interface
Modern, responsive UI with:
- 🎨 Real-time agent progress visualization
- 📊 Live status updates and animations
- 📱 Mobile-friendly responsive design
- 💾 Article history and management
- ⚡ Fast, smooth user experience
- 🌈 Beautiful gradients and transitions

### ✅ RESTful API
Flask backend provides:
- Real-time status updates
- Pipeline execution endpoints
- Article management APIs
- CORS support for frontend

### ✅ ─ run.ps1               # Quick start script
│   └── start.ps1             # Alternative start script
│
└── output_articles/          # Generated articles
```

## 🎯 Features

### ✅ Task Decomposition
Complex journalism workflow broken into three specialized tasks

### ✅ Specialized Agents
Each agent optimized for specific capabilities:
- Research: Information gathering and verification
- Summarizer: Content filtering and prioritization
- Reporter: Professional writing and formatting

### ✅ Memory Management
Shared context system enables agents to:
- Access previous agent outputs
- Maintain pipeline state
- Store execution history

### ✅ Comprehensive Monitoring
Real-time visibility into pipeline execution:
- Color-coded console output
- Per-agent timing metrics
- Error tracking and reporting
- Success/failure summaries

### ✅ Production-Ready
Enterprise-grade features:
- Error handling and retries
- Configuration validation
- Cross-platform compatibility
- Clean separation of concerns

## 📊 Example Output

When you run the pipeline, you'll see:

```
╔═══════════════════════════════════════════════════════════════╗
║        MULTI-AGENT NEWS PIPELINE                              ║
║        Task Decomposition with Specialized Agents             ║
╚═══════════════════════════════════════════════════════════════╝

============================================================
🚀 Starting Multi-Agent News Pipeline
============================================================

────────────────────────────────────────────────────────────
🤖 RESEARCH AGENT
────────────────────────────────────────────────────────────
ℹ Research topic: Recent advances in AI technology
ℹ Gathering information from sources...
✓ Research completed successfully
✓ Research Agent completed in 5.23s

────────────────────────────────────────────────────────────
🤖 SUMMARIZER AGENT
────────────────────────────────────────────────────────────
ℹ Analyzing research data...
ℹ Extracting key story elements...
✓ Summarization completed successfully
✓ Summarizer Agent completed in 3.87s

────────────────────────────────────────────────────────────
🤖 REPORTER AGENT
────────────────────────────────────────────────────────────
ℹ Crafting news article...
ℹ Generating final article with journalistic standards...
✓ Article writing completed successfully
✓ Reporter Agent completed in 6.12s

============================================================
✅ Pipeline Completed Successfully in 15.22s
============================================================

📊 EXECUTION SUMMARY
────────────────────────────────────────────────────────────
✓ Research Agent: 5.23s
✓ Summarizer Agent: 3.87s
✓ Reporter Agent: 6.12s
```

## 🔍 How It Works

1. **User Input**: Provide a news topic via command line or interactive prompt

2. **Research Phase**: Research Agent gathers comprehensive information
   - Multiple sources and perspectives
   - Fact verification
   - Data collection

3. **Summarization Phase**: Summarizer Agent processes research data
   - Filters noise
   - Identifies key points
   - Prioritizes information

4. **Writing Phase**: Reporter Agent creates final article
   - Professional structure
   - Journalistic standards
   - Publication-ready output

5. **Output**: Final article displayed and saved to file

## 🛠️ Configuration

All configuration is managed through environment variables in `.env`:

| Variable | Description | Required |
|----------|-------------|----------|
| `AZURE_OPENAI_API_KEY` | Your Azure OpenAI API key | Yes |
| `AZURE_OPENAI_ENDPOINT` | Your Azure OpenAI endpoint URL | Yes |
| `AZURE_DEPLOYMENT_NAME` | Your deployment name (e.g., gpt-4.1) | Yes |
| `LOG_LEVEL` | Logging level (INFO, DEBUG, WARNING) | No (default: INFO) |
| `MAX_RETRIES` | Maximum retry attempts for API calls | No (default: 3) |
| `TIMEOUT` | API call timeout in seconds | No (default: 30) |

## 🤝 Contributing

This is an educational project demonstrating multi-agent systems. Feel free to:
- Experiment with different agent prompts
- Add new agents for additional capabilities
- Modify the orchestration workflow
- Enhance monitoring and metrics

## 📝 License

This project is for educational purposes.

## 🙏 Acknowledgments

This project demonstrates concepts from:
- Multi-agent systems
- Task decomposition
- Production AI engineering
- Azure OpenAI integration

---

**Built with ❤️ for Assignment 2: Multi-Agent News Pipeline**
