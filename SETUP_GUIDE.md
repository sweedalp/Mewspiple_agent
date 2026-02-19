# SETUP GUIDE - Multi-Agent News Pipeline with Web Interface

## 🎯 Complete Setup Instructions

This guide will help you set up the complete Multi-Agent News Pipeline with the beautiful React web interface.

---

## ✅ Prerequisites Checklist

Before starting, ensure you have:

- [ ] **Python 3.8+** installed
  - Check: `python --version`
  - Download from: https://www.python.org/

- [ ] **Node.js 16+** installed
  - Check: `node --version`
  - Download from: https://nodejs.org/

- [ ] **Azure OpenAI API Access**
  - API Key
  - Endpoint URL
  - Deployment Name (e.g., gpt-4.1)

- [ ] **Git** (optional, for cloning)
  - Check: `git --version`

---

## 📦 Installation Steps

### Step 1: Project Setup

```powershell
# If cloning from Git
git clone <your-repo-url>
cd Mewspiple_agent

# Or if you already have the files
cd c:\Users\HP\Downloads\python_projects\Mewspiple_agent
```

### Step 2: Python Backend Setup

```powershell
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install Python dependencies
pip install -r requirements.txt
```

### Step 3: Frontend Setup

```powershell
# Navigate to frontend directory
cd frontend

# Install Node.js dependencies
npm install

# Go back to root directory
cd ..
```

### Step 4: Configuration

Create a `.env` file in the project root and add your Azure OpenAI credentials:
```
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=your_endpoint_here
AZURE_DEPLOYMENT_NAME=your_deployment_name_here
```

**How to get these values:**
1. Go to [Azure Portal](https://portal.azure.com/)
2. Navigate to your Azure OpenAI resource
3. Find "Keys and Endpoint" in the left menu
4. Copy the Key, Endpoint, and Deployment name

You can also copy from `.env.example` and fill in your values.

---

## 🚀 Running the Application

### Option 1: Automated Quick Start (Recommended)

```powershell
.\run.ps1
```

This script will:
- ✅ Check all dependencies
- 🔧 Install any missing packages
- 🚀 Start Flask backend on port 5000
- ⚛️ Start React frontend on port 3000
- 🌐 Open your browser automatically

### Option 2: Manual Start

**Terminal 1 - Backend:**
```powershell
# Activate virtual environment (if you created one)
.\venv\Scripts\Activate.ps1

# Start Flask server
python app.py
```

**Terminal 2 - Frontend:**
```powershell
# Navigate to frontend
cd frontend

# Start React development server
npm start
```

### Option 3: CLI Only (No Web Interface)

```powershell
python main.py
```

---

## 🌐 Accessing the Application

### Web Interface
- **URL:** http://localhost:3000
- **Features:** Full UI with real-time updates

### API Endpoints
- **Base URL:** http://localhost:5000
- **Health Check:** http://localhost:5000/api/health
- **API Docs:** See README.md for full API reference

---

## 📊 Using the Web Interface

### 1. Generate an Article

1. Enter a news topic in the input field
2. Or click an example topic
3. Click "Generate Article"
4. Watch the agents work in real-time:
   - 🔍 Research Agent gathers information
   - 📊 Summarizer Agent extracts key points
   - ✍️ Reporter Agent writes the article
5. View the final article with metrics

### 2. View Article History

1. Click "Article History" tab
2. Browse all previously generated articles
3. Click any article to preview
4. Download articles as needed

### 3. Features to Try

- **Copy to Clipboard:** Copy generated articles instantly
- **Download:** Save articles as text files
- **Real-time Updates:** Watch agent progress live
- **Responsive Design:** Try on mobile, tablet, or desktop
- **Smooth Animations:** Enjoy the beautiful UI transitions

---

## 🔧 Troubleshooting

### Backend Issues

**Problem:** "Python is not recognized"
```powershell
# Solution: Add Python to PATH or use full path
C:\Python3XX\python.exe app.py
```

**Problem:** "Module not found"
```powershell
# Solution: Reinstall dependencies
pip install -r requirements.txt
```

**Problem:** "Configuration Error"
```powershell
# Solution: Check .env file exists and has correct values
cat .env
```

### Frontend Issues

**Problem:** "Node.js is not recognized"
```powershell
# Solution: Install Node.js from https://nodejs.org/
```

**Problem:** "npm install fails"
```powershell
# Solution: Clear cache and retry
cd frontend
npm cache clean --force
npm install
```

**Problem:** "Port 3000 already in use"
```powershell
# Solution: Kill the process or use different port
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Or set different port
set PORT=3001
npm start
```

### API Connection Issues

**Problem:** "Cannot connect to backend"
- Ensure Flask is running on port 5000
- Check `http://localhost:5000/api/health`
- Check firewall settings

---

## 🎨 Customization

### Change Colors

Edit `frontend/tailwind.config.js`:
```javascript
theme: {
  extend: {
    colors: {
      primary: {
        500: '#YOUR_COLOR',
        // ...
      },
    },
  },
}
```

### Modify Agent Behavior

Edit agent files in `agents/` directory:
- `research_agent.py`
- `summarizer_agent.py`
- `reporter_agent.py`

### Change API Port

Edit `app.py`:
```python
app.run(port=8000)  # Change from 5000
```

Update `frontend/package.json`:
```json
"proxy": "http://localhost:8000"
```

---

## 📝 Testing the Setup

### 1. Test Backend
```powershell
# Test CLI
python main.py --topic "Test topic"

# Test API
curl http://localhost:5000/api/health
```

### 2. Test Frontend
- Navigate to http://localhost:3000
- Should see the landing page
- Try generating an article

### 3. Test Integration
- Enter topic in web interface
- Check if agents execute
- Verify article is generated

---

## 🚀 Production Deployment

### Build Frontend
```powershell
cd frontend
npm run build
cd ..
```

### Run Production Server
```powershell
python app.py
```

The Flask app will serve the built React app from `frontend/build/`.

Access at: http://localhost:5000

---

## 📚 Additional Resources

- **Frontend README:** `frontend/README.md`
- **Main README:** `README.md`
- **API Documentation:** See README.md API section
- **Azure OpenAI Docs:** https://learn.microsoft.com/en-us/azure/ai-services/openai/

---

## 🆘 Getting Help

If you encounter issues:

1. **Check logs** in terminal windows
2. **Verify configuration** in .env file
3. **Test component by component** (Backend → Frontend → Integration)
4. **Check prerequisites** are correctly installed

---

## ✅ Quick Validation Checklist

After setup, verify:

- [ ] Flask backend starts without errors
- [ ] React frontend starts and opens browser
- [ ] Can access http://localhost:3000
- [ ] Can access http://localhost:5000/api/health
- [ ] Can generate an article through UI
- [ ] Article appears in history
- [ ] Can download/copy articles

---

## 🎉 You're Ready!

Once everything is set up, you can:

- Generate professional news articles
- Watch AI agents work in real-time
- Manage your article history
- Use both web and CLI interfaces
- Integrate the API into other projects

**Enjoy your Multi-Agent News Pipeline!** 🚀📰
