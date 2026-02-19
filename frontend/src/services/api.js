import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || '/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Health check
export const checkHealth = async () => {
  const response = await api.get('/health');
  return response.data;
};

// Run pipeline
export const runPipeline = async (topic) => {
  const response = await api.post('/pipeline/run', { topic });
  return response.data;
};

// Get pipeline status
export const getPipelineStatus = async (pipelineId) => {
  const response = await api.get(`/pipeline/${pipelineId}/status`);
  return response.data;
};

// Get pipeline result
export const getPipelineResult = async (pipelineId) => {
  const response = await api.get(`/pipeline/${pipelineId}`);
  return response.data;
};

// List articles
export const listArticles = async () => {
  const response = await api.get('/articles');
  return response.data;
};

// Get specific article
export const getArticle = async (filename) => {
  const response = await api.get(`/articles/${filename}`);
  return response.data;
};

export default api;
