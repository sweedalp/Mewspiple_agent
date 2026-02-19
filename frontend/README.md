# Multi-Agent News Pipeline - Frontend

Beautiful, responsive web interface for the Multi-Agent News Pipeline built with React and Tailwind CSS.

## Features

- ✨ Modern, responsive UI with Tailwind CSS
- 🎨 Real-time agent progress tracking with animations
- 📊 Live status updates from the backend
- 📱 Mobile-friendly responsive design
- 🎯 Interactive agent visualization
- 📝 Article history and management
- 💾 Download and copy generated articles
- 🌈 Beautiful gradients and smooth animations

## Tech Stack

- **React 18** - Frontend framework
- **Tailwind CSS** - Utility-first CSS framework
- **Framer Motion** - Animation library
- **Lucide React** - Beautiful icons
- **Axios** - HTTP client

## Getting Started

### Prerequisites

- Node.js (v16 or higher)
- npm or yarn

### Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

### Development

Start the development server:
```bash
npm start
```

The app will open at [http://localhost:3000](http://localhost:3000)

Make sure the Flask backend is running at [http://localhost:5000](http://localhost:5000)

### Build for Production

Create an optimized production build:
```bash
npm run build
```

The build files will be in the `build` folder, which the Flask app will serve in production.

## Project Structure

```
frontend/
├── public/
│   └── index.html           # HTML template
├── src/
│   ├── components/          # React components
│   │   ├── Header.js        # App header
│   │   ├── TopicInput.js    # Topic input form
│   │   ├── StatusBar.js     # Status indicator
│   │   ├── AgentPipeline.js # Agent visualization
│   │   ├── ArticleDisplay.js # Article viewer
│   │   └── ArticleHistory.js # History viewer
│   ├── services/
│   │   └── api.js           # API client
│   ├── App.js               # Main app component
│   ├── index.js             # Entry point
│   └── index.css            # Global styles
├── package.json             # Dependencies
├── tailwind.config.js       # Tailwind configuration
└── postcss.config.js        # PostCSS configuration
```

## Component Overview

### Header
- App branding and navigation
- System status indicator

### TopicInput
- News topic input with example suggestions
- Character counter
- Form validation

### AgentPipeline
- Real-time visualization of agent execution
- Progress bars for each agent
- Status messages and updates
- Pipeline flow diagram

### ArticleDisplay
- Generated article viewer
- Metrics dashboard (time, word count, etc.)
- Copy and download functionality

### ArticleHistory
- List of all generated articles
- Article preview modal
- Download previous articles

## API Integration

The frontend communicates with the Flask backend through REST APIs:

- `POST /api/pipeline/run` - Start pipeline
- `GET /api/pipeline/:id/status` - Get status updates
- `GET /api/articles` - List all articles
- `GET /api/articles/:filename` - Get specific article

## Customization

### Colors

Edit `tailwind.config.js` to customize the color scheme:

```javascript
theme: {
  extend: {
    colors: {
      primary: {
        // Your custom colors
      },
    },
  },
}
```

### Animations

Modify animations in `src/index.css` or component files using Framer Motion.

## Responsive Design

The app is fully responsive and optimized for:
- 📱 Mobile devices (320px+)
- 📱 Tablets (768px+)
- 💻 Desktops (1024px+)
- 🖥️ Large screens (1280px+)

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
