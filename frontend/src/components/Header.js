import React from 'react';
import { motion } from 'framer-motion';
import { Newspaper, Sparkles } from 'lucide-react';

const Header = () => {
  return (
    <motion.header 
      initial={{ y: -100 }}
      animate={{ y: 0 }}
      className="bg-white border-b border-gray-200 shadow-sm sticky top-0 z-50"
    >
      <div className="container mx-auto px-4 py-4 max-w-7xl">
        <div className="flex items-center justify-between">
          <motion.div 
            className="flex items-center space-x-3"
            whileHover={{ scale: 1.02 }}
          >
            <div className="bg-gradient-to-br from-primary-500 to-purple-600 p-2 rounded-xl">
              <Newspaper className="text-white" size={28} />
            </div>
            <div>
              <h1 className="text-2xl font-bold bg-gradient-to-r from-primary-600 to-purple-600 bg-clip-text text-transparent">
                Multi-Agent News Pipeline
              </h1>
              <p className="text-sm text-gray-500 flex items-center gap-1">
                <Sparkles size={12} className="text-yellow-500" />
                AI-Powered News Generation
              </p>
            </div>
          </motion.div>
          
          <div className="hidden md:flex items-center space-x-6">
            <div className="flex items-center space-x-2">
              <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
              <span className="text-sm text-gray-600">System Active</span>
            </div>
          </div>
        </div>
      </div>
    </motion.header>
  );
};

export default Header;
