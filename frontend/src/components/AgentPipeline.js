import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Search, FileText, PenTool, CheckCircle, Loader, AlertCircle, RotateCcw } from 'lucide-react';

const AgentPipeline = ({ status, updates, topic, onReset }) => {
  const [agentStates, setAgentStates] = useState({
    'Research Agent': 'pending',
    'Summarizer Agent': 'pending',
    'Reporter Agent': 'pending'
  });

  const [agentProgress, setAgentProgress] = useState({
    'Research Agent': 0,
    'Summarizer Agent': 0,
    'Reporter Agent': 0
  });

  const [currentMessages, setCurrentMessages] = useState({});

  useEffect(() => {
    const newStates = { ...agentStates };
    const newProgress = { ...agentProgress };
    const newMessages = { ...currentMessages };

    updates.forEach(update => {
      if (update.type === 'agent_start' && update.data?.agent) {
        const agentName = update.data.agent;
        newStates[agentName] = 'running';
        newMessages[agentName] = update.data.task || 'Processing...';
      } else if (update.type === 'agent_end' && update.data?.agent) {
        const agentName = update.data.agent;
        newStates[agentName] = update.data.success ? 'completed' : 'failed';
        newProgress[agentName] = 100;
      } else if (update.type === 'info' && update.message) {
        // Update message for currently running agent
        const runningAgent = Object.keys(newStates).find(
          agent => newStates[agent] === 'running'
        );
        if (runningAgent) {
          newMessages[runningAgent] = update.message;
          // Simulate progress
          if (newProgress[runningAgent] < 90) {
            newProgress[runningAgent] = Math.min(90, newProgress[runningAgent] + 15);
          }
        }
      }
    });

    setAgentStates(newStates);
    setAgentProgress(newProgress);
    setCurrentMessages(newMessages);
  }, [updates]);

  const agents = [
    {
      name: 'Research Agent',
      icon: Search,
      color: 'blue',
      description: 'Gathers raw information from multiple sources, verifies facts, and collects relevant data points',
      role: 'Information Gathering'
    },
    {
      name: 'Summarizer Agent',
      icon: FileText,
      color: 'purple',
      description: 'Condenses information, filters noise, and identifies the most important elements of the story',
      role: 'Content Analysis'
    },
    {
      name: 'Reporter Agent',
      icon: PenTool,
      color: 'green',
      description: 'Produces the final narrative with proper structure, tone, and journalistic standards',
      role: 'Article Writing'
    }
  ];

  const getStateIcon = (state) => {
    switch (state) {
      case 'running':
        return <Loader className="animate-spin" size={24} />;
      case 'completed':
        return <CheckCircle size={24} />;
      case 'failed':
        return <AlertCircle size={24} />;
      default:
        return <div className="w-6 h-6 rounded-full border-2 border-gray-300" />;
    }
  };

  const getColorClasses = (color, state) => {
    const colors = {
      blue: {
        border: 'border-blue-500',
        bg: 'bg-blue-50',
        text: 'text-blue-700',
        icon: 'text-blue-600',
        progress: 'bg-blue-500'
      },
      purple: {
        border: 'border-purple-500',
        bg: 'bg-purple-50',
        text: 'text-purple-700',
        icon: 'text-purple-600',
        progress: 'bg-purple-500'
      },
      green: {
        border: 'border-green-500',
        bg: 'bg-green-50',
        text: 'text-green-700',
        icon: 'text-green-600',
        progress: 'bg-green-500'
      }
    };

    const stateClasses = {
      pending: 'opacity-60',
      running: 'shadow-xl scale-105',
      completed: 'opacity-90',
      failed: 'opacity-70'
    };

    return { ...colors[color], stateClass: stateClasses[state] };
  };

  return (
    <div className="space-y-6">
      {/* Topic Display */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="card bg-gradient-to-r from-primary-50 to-purple-50"
      >
        <div className="flex items-start justify-between">
          <div className="flex-1">
            <h3 className="text-sm font-semibold text-gray-600 mb-2">Current Topic:</h3>
            <p className="text-lg font-medium text-gray-800">{topic}</p>
          </div>
          {(status === 'completed' || status === 'failed') && (
            <motion.button
              onClick={onReset}
              className="btn-secondary flex items-center gap-2"
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
            >
              <RotateCcw size={16} />
              New Topic
            </motion.button>
          )}
        </div>
      </motion.div>

      {/* Agent Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {agents.map((agent, index) => {
          const state = agentStates[agent.name];
          const progress = agentProgress[agent.name];
          const message = currentMessages[agent.name];
          const classes = getColorClasses(agent.color, state);
          const Icon = agent.icon;

          return (
            <motion.div
              key={agent.name}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              className={`agent-card ${classes.border} ${classes.stateClass} transition-all duration-300`}
            >
              {/* Agent Header */}
              <div className="flex items-center justify-between mb-4">
                <div className={`p-3 rounded-xl ${classes.bg}`}>
                  <Icon className={classes.icon} size={28} />
                </div>
                <div className={classes.icon}>
                  {getStateIcon(state)}
                </div>
              </div>

              {/* Agent Info */}
              <div className="mb-4">
                <h3 className="text-xl font-bold text-gray-800 mb-1">
                  {agent.name.replace(' Agent', '')}
                </h3>
                <p className="text-xs font-semibold text-gray-500 mb-2">
                  {agent.role}
                </p>
                <p className="text-sm text-gray-600 leading-relaxed">
                  {agent.description}
                </p>
              </div>

              {/* Progress Bar */}
              {state !== 'pending' && (
                <div className="space-y-2">
                  <div className="flex justify-between text-xs text-gray-600">
                    <span className="font-medium">
                      {state === 'running' ? 'In Progress' : 
                       state === 'completed' ? 'Completed' : 'Failed'}
                    </span>
                    <span>{progress}%</span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-2 overflow-hidden">
                    <motion.div
                      className={`h-full ${classes.progress} rounded-full`}
                      initial={{ width: 0 }}
                      animate={{ width: `${progress}%` }}
                      transition={{ duration: 0.5 }}
                    />
                  </div>
                  {message && state === 'running' && (
                    <motion.p
                      initial={{ opacity: 0 }}
                      animate={{ opacity: 1 }}
                      className="text-xs text-gray-600 italic mt-2 flex items-center"
                    >
                      <span className="mr-2">💬</span>
                      {message}
                    </motion.p>
                  )}
                </div>
              )}

              {/* State Badge */}
              {state === 'pending' && (
                <div className="mt-4 text-center py-2 bg-gray-100 rounded-lg text-sm text-gray-500">
                  Waiting...
                </div>
              )}
            </motion.div>
          );
        })}
      </div>

      {/* Pipeline Flow Visualization */}
      <div className="hidden md:block">
        <div className="flex items-center justify-center space-x-4 py-4">
          {agents.map((agent, index) => (
            <React.Fragment key={agent.name}>
              <motion.div
                className={`w-12 h-12 rounded-full flex items-center justify-center ${
                  agentStates[agent.name] === 'completed' ? 'bg-green-500' :
                  agentStates[agent.name] === 'running' ? 'bg-blue-500' :
                  'bg-gray-300'
                } transition-colors duration-500`}
                animate={agentStates[agent.name] === 'running' ? { scale: [1, 1.1, 1] } : {}}
                transition={{ duration: 1, repeat: Infinity }}
              >
                <span className="text-white font-bold">{index + 1}</span>
              </motion.div>
              {index < agents.length - 1 && (
                <motion.div
                  className="w-16 h-1 bg-gray-300 rounded"
                  animate={{
                    backgroundColor: agentStates[agents[index + 1].name] !== 'pending' ? '#10b981' : '#d1d5db'
                  }}
                  transition={{ duration: 0.5 }}
                />
              )}
            </React.Fragment>
          ))}
        </div>
      </div>
    </div>
  );
};

export default AgentPipeline;
