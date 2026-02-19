import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { Send, Lightbulb } from 'lucide-react';

const TopicInput = ({ onSubmit }) => {
  const [topic, setTopic] = useState('');
  const [isHovered, setIsHovered] = useState(false);

  const exampleTopics = [
    "Recent advances in AI technology",
    "Climate change impact on agriculture",
    "The future of electric vehicles",
    "Breakthrough in quantum computing",
    "Space exploration missions 2026"
  ];

  const handleSubmit = (e) => {
    e.preventDefault();
    if (topic.trim()) {
      onSubmit(topic.trim());
    }
  };

  const handleExampleClick = (example) => {
    setTopic(example);
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="card max-w-3xl mx-auto"
    >
      <div className="text-center mb-6">
        <h2 className="text-3xl font-bold text-gray-800 mb-2">
          What story should we cover?
        </h2>
        <p className="text-gray-600">
          Enter a news topic and our AI agents will research, analyze, and write a complete article
        </p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-4">
        <div className="relative">
          <textarea
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            placeholder="Enter your news topic here... (e.g., 'Recent developments in renewable energy')"
            className="input-field min-h-[120px] resize-none"
            onMouseEnter={() => setIsHovered(true)}
            onMouseLeave={() => setIsHovered(false)}
          />
          <motion.div
            animate={{ opacity: isHovered ? 1 : 0.5 }}
            className="absolute bottom-3 right-3 text-gray-400 text-sm"
          >
            {topic.length} characters
          </motion.div>
        </div>

        <motion.button
          type="submit"
          disabled={!topic.trim()}
          className="btn-primary w-full flex items-center justify-center gap-2"
          whileHover={{ scale: 1.02 }}
          whileTap={{ scale: 0.98 }}
        >
          <Send size={20} />
          Generate Article
        </motion.button>
      </form>

      {/* Example Topics */}
      <div className="mt-6">
        <div className="flex items-center gap-2 mb-3">
          <Lightbulb size={16} className="text-yellow-500" />
          <span className="text-sm font-semibold text-gray-700">Example Topics:</span>
        </div>
        <div className="flex flex-wrap gap-2">
          {exampleTopics.map((example, index) => (
            <motion.button
              key={index}
              onClick={() => handleExampleClick(example)}
              className="px-3 py-1 bg-gray-100 hover:bg-primary-100 text-gray-700 hover:text-primary-700 rounded-full text-sm transition-colors"
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
            >
              {example}
            </motion.button>
          ))}
        </div>
      </div>
    </motion.div>
  );
};

export default TopicInput;
