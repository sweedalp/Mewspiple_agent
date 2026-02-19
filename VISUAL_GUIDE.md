# 🎯 QUICK START - Visual Guide

## Step-by-Step: Get Running in 3 Minutes

```
┌─────────────────────────────────────────────────────────────┐
│                    STEP 1: INSTALL                          │
└─────────────────────────────────────────────────────────────┘

Open PowerShell in project folder and run:

pip install -r requirements.txt
cd frontend
npm install
cd ..

⏱️ Takes: ~2 minutes


┌─────────────────────────────────────────────────────────────┐
│                    STEP 2: START                            │
└─────────────────────────────────────────────────────────────┘

Run the quick start script:

.\run.ps1

✨ This will:
  • ✅ Check dependencies
  • 🚀 Start Flask backend (Port 5000)
  • ⚛️ Start React frontend (Port 3000)
  • 🌐 Open browser automatically

⏱️ Takes: ~30 seconds


┌─────────────────────────────────────────────────────────────┐
│                    STEP 3: USE                              │
└─────────────────────────────────────────────────────────────┘

Browser opens at: http://localhost:3000

1. Enter a news topic
2. Click "Generate Article"
3. Watch agents work in real-time! 🤖

⏱️ Article ready in: ~15-30 seconds
```

---

## 🎬 Visual Workflow

```
USER INPUT (Web Interface)
│
│  "Write about AI in healthcare"
│
▼
┌─────────────────────────────────────┐
│     REACT FRONTEND                  │
│  (http://localhost:3000)            │
│                                     │
│  • Beautiful UI                     │
│  • Real-time updates                │
│  • Responsive design                │
└──────────────┬──────────────────────┘
               │ HTTP POST
               │ /api/pipeline/run
               ▼
┌─────────────────────────────────────┐
│     FLASK API BACKEND               │
│  (http://localhost:5000)            │
│                                     │
│  • REST API endpoints               │
│  • Real-time status updates         │
│  • Article management               │
└──────────────┬──────────────────────┘
               │
               │ Triggers
               ▼
┌─────────────────────────────────────┐
│     ORCHESTRATOR                    │
│                                     │
│  • Manages agent workflow           │
│  • Coordinates execution            │
│  • Tracks progress                  │
└──────────────┬──────────────────────┘
               │
               │ Executes Sequentially
               ▼
┌─────────────────────────────────────┐
│  AGENT 1: 🔍 RESEARCH              │
├─────────────────────────────────────┤
│  • Gathers information              │
│  • Verifies facts                   │
│  • Collects data points             │
│                                     │
│  Duration: ~5-8 seconds             │
└──────────────┬──────────────────────┘
               │ Passes data via Memory
               ▼
┌─────────────────────────────────────┐
│  AGENT 2: 📊 SUMMARIZER            │
├─────────────────────────────────────┤
│  • Condenses information            │
│  • Filters noise                    │
│  • Identifies key points            │
│                                     │
│  Duration: ~3-5 seconds             │
└──────────────┬──────────────────────┘
               │ Passes data via Memory
               ▼
┌─────────────────────────────────────┐
│  AGENT 3: ✍️ REPORTER              │
├─────────────────────────────────────┤
│  • Writes article                   │
│  • Applies journalism standards     │
│  • Formats professionally           │
│                                     │
│  Duration: ~6-10 seconds            │
└──────────────┬──────────────────────┘
               │
               │ Returns final article
               ▼
┌─────────────────────────────────────┐
│     MEMORY SYSTEM                   │
│                                     │
│  • Stores intermediate results      │
│  • Maintains context                │
│  • Tracks history                   │
└──────────────┬──────────────────────┘
               │
               │ Sends status updates
               ▼
┌─────────────────────────────────────┐
│     FRONTEND DISPLAY                │
│                                     │
│  • Shows final article              │
│  • Displays metrics                 │
│  • Enables download/copy            │
└─────────────────────────────────────┘
               │
               │ Saves to file
               ▼
┌─────────────────────────────────────┐
│     output_articles/                │
│  article_timestamp.txt              │
└─────────────────────────────────────┘
```

---

## 🎨 UI Flow

```
┌──────────────────────────────────────────────┐
│         LANDING PAGE                         │
│                                              │
│  ┌────────────────────────────────────┐     │
│  │  Multi-Agent News Pipeline         │     │
│  │  AI-Powered News Generation        │     │
│  └────────────────────────────────────┘     │
│                                              │
│  ┌────────────────────────────────────┐     │
│  │ Enter news topic...                │     │
│  │                                    │     │
│  └────────────────────────────────────┘     │
│                                              │
│  [ Generate Article ]  [ History ]          │
│                                              │
│  Example Topics:                             │
│  • AI technology • Climate change           │
│  • Electric vehicles • Space exploration    │
└──────────────────────────────────────────────┘
              │
              │ User clicks Generate
              ▼
┌──────────────────────────────────────────────┐
│         AGENT EXECUTION VIEW                 │
│                                              │
│  Topic: "Recent advances in AI"             │
│                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │🔍Research│  │📊Summary │  │✍️Reporter│  │
│  │  Agent   │  │  Agent   │  │  Agent   │  │
│  │          │  │          │  │          │  │
│  │ [====90%]│  │ [===30%] │  │ [      ] │  │
│  │ Running  │  │ Waiting  │  │ Pending  │  │
│  └──────────┘  └──────────┘  └──────────┘  │
│                                              │
│  💬 "Gathering information from sources..."  │
│                                              │
│  Pipeline Progress:  ●━━━━○━━━━○            │
└──────────────────────────────────────────────┘
              │
              │ All agents complete
              ▼
┌──────────────────────────────────────────────┐
│         ARTICLE DISPLAY                      │
│                                              │
│  ┌────────────────────────────────────┐     │
│  │ ⏱️ Time: 15.2s │ 📝 Words: 487    │     │
│  │ ✅ Agents: 3   │ 💾 Size: 3.2KB   │     │
│  └────────────────────────────────────┘     │
│                                              │
│  ┌────────────────────────────────────┐     │
│  │  📄 Generated Article               │     │
│  │  ──────────────────────────────    │     │
│  │                                     │     │
│  │  [Article content displayed here]  │     │
│  │                                     │     │
│  │                                     │     │
│  └────────────────────────────────────┘     │
│                                              │
│  [ 📋 Copy ]  [ 💾 Download ]               │
│                                              │
│  ✅ Article Generated Successfully!          │
└──────────────────────────────────────────────┘
```

---

## 🔥 Key Features Visualized

### Real-Time Updates
```
User clicks Generate
      ↓
Frontend polls /api/pipeline/status every 1 second
      ↓
Backend returns:
  • Agent status changes
  • Progress percentages
  • Status messages
      ↓
Frontend updates UI immediately with animations
```

### Responsive Design
```
Mobile (< 768px)     Tablet (768-1024px)    Desktop (> 1024px)
┌─────────┐          ┌─────────┬─────────┐  ┌──────┬──────┬──────┐
│ Agent 1 │          │ Agent 1 │ Agent 2 │  │Agent1│Agent2│Agent3│
├─────────┤          ├─────────┴─────────┤  ├──────┴──────┴──────┤
│ Agent 2 │          │      Agent 3      │  │    Full Width      │
├─────────┤          └───────────────────┘  └────────────────────┘
│ Agent 3 │
└─────────┘
```

### Cursor Activity
```
🖱️ Hover on button    → Scale up + Shadow
👆 Click button       → Scale down
⏳ Loading           → Spinning animation
✔️ Success           → Bounce animation
📊 Progress          → Smooth fill animation
```

---

## 📊 Performance Metrics

```
Average Article Generation Time:
├─ Research Agent:    5-8 seconds
├─ Summarizer Agent:  3-5 seconds
└─ Reporter Agent:    6-10 seconds
   ────────────────────────────────
   Total:            15-25 seconds

Frontend Load Time:   < 2 seconds
API Response Time:    < 100ms
Real-time Updates:    Every 1 second
```

---

## 🎯 Usage Statistics

```
Single Run Resources:
├─ API Calls:         3 (one per agent)
├─ Tokens Used:       ~1000-2000
├─ Memory Used:       ~50MB
└─ Network Requests:  ~20 (polling)

Storage:
├─ Each Article:      ~3-5KB
├─ Metadata:          ~1KB
└─ Total per run:     ~5KB
```

---

## 🛠️ Troubleshooting Map

```
Problem: Can't start
├─ Check: Python installed? → python --version
├─ Check: Node.js installed? → node --version
└─ Fix: Install missing dependencies

Problem: Backend fails
├─ Check: .env file exists?
├─ Check: Correct API keys?
└─ Fix: Verify configuration

Problem: Frontend fails
├─ Check: npm install ran?
├─ Check: Port 3000 free?
└─ Fix: Kill process, restart

Problem: Can't connect
├─ Check: Both servers running?
├─ Check: Correct ports (3000, 5000)?
└─ Fix: Restart both servers
```

---

## ✅ Success Checklist

After running `.\run.ps1`, verify:

```
□ Two PowerShell windows opened
□ Flask server shows "Running on http://127.0.0.1:5000"
□ React shows "webpack compiled successfully"
□ Browser opens automatically to localhost:3000
□ Can see the landing page
□ Can enter text in topic input
□ "Generate Article" button is clickable
```

If all checked, you're ready! 🚀

---

## 🎉 Enjoy Your Multi-Agent News Pipeline!

**You now have a production-ready, full-stack AI application!**

Generate articles, explore the code, customize the design, and have fun! 📰✨
