import React from 'react';
import { motion } from 'framer-motion';
import { AlertCircle, CheckCircle, Loader, Info } from 'lucide-react';

const StatusBar = ({ status, error }) => {
  const statusConfig = {
    idle: {
      icon: null,
      text: '',
      color: 'gray',
      show: false
    },
    starting: {
      icon: Loader,
      text: 'Initializing pipeline...',
      color: 'blue',
      show: true,
      animate: true
    },
    running: {
      icon: Loader,
      text: 'Pipeline in progress...',
      color: 'blue',
      show: true,
      animate: true
    },
    completed: {
      icon: CheckCircle,
      text: 'Pipeline completed successfully!',
      color: 'green',
      show: true
    },
    failed: {
      icon: AlertCircle,
      text: error || 'Pipeline failed',
      color: 'red',
      show: true
    }
  };

  const config = statusConfig[status] || statusConfig.idle;

  if (!config.show) return null;

  const Icon = config.icon;

  return (
    <motion.div
      initial={{ opacity: 0, y: -20 }}
      animate={{ opacity: 1, y: 0 }}
      className={`mb-6 p-4 rounded-xl border-2 flex items-center gap-3 ${
        config.color === 'blue' ? 'bg-blue-50 border-blue-200' :
        config.color === 'green' ? 'bg-green-50 border-green-200' :
        config.color === 'red' ? 'bg-red-50 border-red-200' :
        'bg-gray-50 border-gray-200'
      }`}
    >
      {Icon && (
        <motion.div
          animate={config.animate ? { rotate: 360 } : {}}
          transition={config.animate ? { duration: 1, repeat: Infinity, ease: "linear" } : {}}
        >
          <Icon 
            className={`${
              config.color === 'blue' ? 'text-blue-600' :
              config.color === 'green' ? 'text-green-600' :
              config.color === 'red' ? 'text-red-600' :
              'text-gray-600'
            }`}
            size={24}
          />
        </motion.div>
      )}
      <span className={`font-semibold ${
        config.color === 'blue' ? 'text-blue-800' :
        config.color === 'green' ? 'text-green-800' :
        config.color === 'red' ? 'text-red-800' :
        'text-gray-800'
      }`}>
        {config.text}
      </span>
    </motion.div>
  );
};

export default StatusBar;
