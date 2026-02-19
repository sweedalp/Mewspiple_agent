import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import Header from './components/Header';
import TopicInput from './components/TopicInput';
import AgentPipeline from './components/AgentPipeline';
import ArticleDisplay from './components/ArticleDisplay';
import ArticleHistory from './components/ArticleHistory';
import StatusBar from './components/StatusBar';
import { runPipeline, getPipelineStatus } from './services/api';

function App() {
  const [topic, setTopic] = useState('');
  const [pipelineId, setPipelineId] = useState(null);
  const [pipelineStatus, setPipelineStatus] = useState('idle');
  const [updates, setUpdates] = useState([]);
  const [finalArticle, setFinalArticle] = useState(null);
  const [metrics, setMetrics] = useState(null);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('generate');

  // Poll for pipeline status updates
  useEffect(() => {
    if (!pipelineId || pipelineStatus === 'completed' || pipelineStatus === 'failed') {
      return;
    }

    const interval = setInterval(async () => {
      try {
        const status = await getPipelineStatus(pipelineId);
        
        setPipelineStatus(status.status);
        
        if (status.updates && status.updates.length > 0) {
          setUpdates(prev => [...prev, ...status.updates]);
        }
        
        if (status.status === 'completed' && status.result) {
          setFinalArticle(status.result.final_article);
          setMetrics(status.result.metrics);
        } else if (status.status === 'failed') {
          setError(status.error || 'Pipeline failed');
        }
      } catch (err) {
        console.error('Error polling status:', err);
      }
    }, 1000);

    return () => clearInterval(interval);
  }, [pipelineId, pipelineStatus]);

  const handleStartPipeline = async (inputTopic) => {
    try {
      setError(null);
      setUpdates([]);
      setFinalArticle(null);
      setMetrics(null);
      setTopic(inputTopic);
      setPipelineStatus('starting');
      
      const result = await runPipeline(inputTopic);
      setPipelineId(result.pipeline_id);
      setPipelineStatus('running');
    } catch (err) {
      setError(err.message);
      setPipelineStatus('idle');
    }
  };

  const handleReset = () => {
    setPipelineId(null);
    setPipelineStatus('idle');
    setUpdates([]);
    setFinalArticle(null);
    setMetrics(null);
    setError(null);
    setTopic('');
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      <Header />
      
      <main className="container mx-auto px-4 py-8 max-w-7xl">
        {/* Tab Navigation */}
        <div className="mb-8">
          <div className="flex space-x-2 bg-white rounded-lg p-1 shadow-md w-fit">
            <button
              onClick={() => setActiveTab('generate')}
              className={`px-6 py-2 rounded-md font-semibold transition-all ${
                activeTab === 'generate'
                  ? 'bg-primary-600 text-white shadow-md'
                  : 'text-gray-600 hover:bg-gray-100'
              }`}
            >
              Generate Article
            </button>
            <button
              onClick={() => setActiveTab('history')}
              className={`px-6 py-2 rounded-md font-semibold transition-all ${
                activeTab === 'history'
                  ? 'bg-primary-600 text-white shadow-md'
                  : 'text-gray-600 hover:bg-gray-100'
              }`}
            >
              Article History
            </button>
          </div>
        </div>

        <AnimatePresence mode="wait">
          {activeTab === 'generate' ? (
            <motion.div
              key="generate"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.3 }}
            >
              {/* Status Bar */}
              <StatusBar status={pipelineStatus} error={error} />

              {/* Topic Input */}
              {pipelineStatus === 'idle' && (
                <TopicInput onSubmit={handleStartPipeline} />
              )}

              {/* Agent Pipeline Visualization */}
              {pipelineStatus !== 'idle' && (
                <AgentPipeline
                  status={pipelineStatus}
                  updates={updates}
                  topic={topic}
                  onReset={handleReset}
                />
              )}

              {/* Article Display */}
              {finalArticle && (
                <ArticleDisplay
                  article={finalArticle}
                  topic={topic}
                  metrics={metrics}
                />
              )}
            </motion.div>
          ) : (
            <motion.div
              key="history"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.3 }}
            >
              <ArticleHistory />
            </motion.div>
          )}
        </AnimatePresence>
      </main>

      {/* Footer */}
      <footer className="mt-16 py-8 bg-white border-t border-gray-200">
        <div className="container mx-auto px-4 text-center">
          <p className="text-gray-600">
            <span className="font-semibold">Multi-Agent News Pipeline</span> 
            {' '}- Powered by Azure OpenAI
          </p>
          <p className="text-sm text-gray-500 mt-2">
            Built with React, Tailwind CSS, and Flask
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;
