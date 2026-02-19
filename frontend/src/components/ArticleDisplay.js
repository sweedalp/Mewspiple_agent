import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { FileText, Download, Copy, CheckCheck, Clock, TrendingUp } from 'lucide-react';

const ArticleDisplay = ({ article, topic, metrics }) => {
  const [copied, setCopied] = useState(false);

  const handleCopy = () => {
    navigator.clipboard.writeText(article);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleDownload = () => {
    const blob = new Blob([article], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `article_${Date.now()}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  };

  const calculateTotalTime = () => {
    if (!metrics?.agent_executions) return 0;
    return Object.values(metrics.agent_executions).reduce(
      (sum, agent) => sum + (agent.duration || 0),
      0
    );
  };

  const totalTime = calculateTotalTime();

  return (
    <motion.div
      initial={{ opacity: 0, y: 30 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      className="mt-8 space-y-6"
    >
      {/* Metrics Bar */}
      {metrics && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.2 }}
            className="card bg-gradient-to-br from-blue-50 to-blue-100 border-blue-200"
          >
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-blue-600 font-semibold mb-1">Total Time</p>
                <p className="text-2xl font-bold text-blue-800">
                  {totalTime.toFixed(2)}s
                </p>
              </div>
              <Clock className="text-blue-500" size={32} />
            </div>
          </motion.div>

          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.3 }}
            className="card bg-gradient-to-br from-green-50 to-green-100 border-green-200"
          >
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-green-600 font-semibold mb-1">Agents Used</p>
                <p className="text-2xl font-bold text-green-800">3</p>
              </div>
              <TrendingUp className="text-green-500" size={32} />
            </div>
          </motion.div>

          <motion.div
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.4 }}
            className="card bg-gradient-to-br from-purple-50 to-purple-100 border-purple-200"
          >
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-purple-600 font-semibold mb-1">Word Count</p>
                <p className="text-2xl font-bold text-purple-800">
                  {article.split(/\s+/).length}
                </p>
              </div>
              <FileText className="text-purple-500" size={32} />
            </div>
          </motion.div>
        </div>
      )}

      {/* Article Card */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.5 }}
        className="card"
      >
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center gap-3">
            <div className="bg-gradient-to-br from-primary-500 to-purple-600 p-2 rounded-lg">
              <FileText className="text-white" size={24} />
            </div>
            <div>
              <h2 className="text-2xl font-bold text-gray-800">Generated Article</h2>
              <p className="text-sm text-gray-500">Ready for publication</p>
            </div>
          </div>

          <div className="flex gap-2">
            <motion.button
              onClick={handleCopy}
              className="btn-secondary flex items-center gap-2"
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
            >
              {copied ? (
                <>
                  <CheckCheck size={16} />
                  Copied!
                </>
              ) : (
                <>
                  <Copy size={16} />
                  Copy
                </>
              )}
            </motion.button>

            <motion.button
              onClick={handleDownload}
              className="btn-primary flex items-center gap-2"
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
            >
              <Download size={16} />
              Download
            </motion.button>
          </div>
        </div>

        {/* Article Content */}
        <div className="prose prose-lg max-w-none">
          <div className="bg-gray-50 p-6 rounded-xl border border-gray-200">
            <pre className="whitespace-pre-wrap font-sans text-gray-800 leading-relaxed">
              {article}
            </pre>
          </div>
        </div>
      </motion.div>

      {/* Success Message */}
      <motion.div
        initial={{ opacity: 0, scale: 0.8 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ delay: 0.6 }}
        className="text-center py-8 bg-gradient-to-r from-green-50 to-emerald-50 rounded-xl border-2 border-green-200"
      >
        <div className="inline-flex items-center justify-center w-16 h-16 bg-green-500 rounded-full mb-4">
          <CheckCheck className="text-white" size={32} />
        </div>
        <h3 className="text-2xl font-bold text-gray-800 mb-2">
          Article Generated Successfully!
        </h3>
        <p className="text-gray-600">
          Your AI-powered news article is ready. You can copy, download, or generate another article.
        </p>
      </motion.div>
    </motion.div>
  );
};

export default ArticleDisplay;
