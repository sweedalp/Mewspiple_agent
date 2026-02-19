"""
Flask API Backend for Multi-Agent News Pipeline
Provides REST API endpoints for the React frontend
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys
from datetime import datetime
import threading
import queue
import json

from config import Config
from orchestrator import NewsOrchestrator
from monitoring import PipelineMonitor


# Custom monitor that sends updates to the frontend
class WebMonitor(PipelineMonitor):
    """Extended monitor that pushes updates to a queue for frontend consumption"""
    
    def __init__(self, update_queue, log_level="INFO"):
        super().__init__(log_level)
        self.update_queue = update_queue
    
    def _send_update(self, update_type, message, data=None):
        """Send update to the queue"""
        self.update_queue.put({
            "type": update_type,
            "message": message,
            "data": data,
            "timestamp": datetime.now().isoformat()
        })
    
    def start_pipeline(self):
        super().start_pipeline()
        self._send_update("pipeline_start", "Pipeline started", {"status": "running"})
    
    def end_pipeline(self, success=True):
        super().end_pipeline(success)
        self._send_update("pipeline_end", "Pipeline completed", {
            "status": "completed" if success else "failed",
            "success": success
        })
    
    def log_agent_start(self, agent_name, task):
        super().log_agent_start(agent_name, task)
        self._send_update("agent_start", f"{agent_name} started", {
            "agent": agent_name,
            "task": task,
            "status": "running"
        })
    
    def log_agent_end(self, agent_name, success=True):
        super().log_agent_end(agent_name, success)
        duration = 0
        if agent_name in self.metrics["agent_executions"]:
            duration = self.metrics["agent_executions"][agent_name].get("duration", 0)
        
        self._send_update("agent_end", f"{agent_name} completed", {
            "agent": agent_name,
            "status": "completed" if success else "failed",
            "success": success,
            "duration": duration
        })
    
    def log_info(self, message, prefix="ℹ"):
        super().log_info(message, prefix)
        self._send_update("info", message, {"level": "info"})
    
    def log_success(self, message, prefix="✓"):
        super().log_success(message, prefix)
        self._send_update("success", message, {"level": "success"})
    
    def log_error(self, message, error=None, prefix="✗"):
        super().log_error(message, error, prefix)
        self._send_update("error", message, {
            "level": "error",
            "error": str(error) if error else None
        })


# Initialize Flask app
app = Flask(__name__, static_folder='frontend/build', static_url_path='')
CORS(app)

# Store active pipeline runs
active_pipelines = {}


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        Config.validate()
        return jsonify({
            "status": "healthy",
            "message": "API is running and configured",
            "timestamp": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({
            "status": "unhealthy",
            "message": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/config', methods=['GET'])
def get_config():
    """Get configuration status"""
    try:
        Config.validate()
        return jsonify({
            "configured": True,
            "deployment": Config.AZURE_DEPLOYMENT_NAME,
            "api_version": Config.API_VERSION
        })
    except Exception as e:
        return jsonify({
            "configured": False,
            "error": str(e)
        }), 400


@app.route('/api/pipeline/run', methods=['POST'])
def run_pipeline():
    """Run the news pipeline"""
    data = request.get_json()
    
    if not data or 'topic' not in data:
        return jsonify({
            "success": False,
            "error": "Topic is required"
        }), 400
    
    topic = data['topic']
    pipeline_id = f"pipeline_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    # Create update queue for this pipeline
    update_queue = queue.Queue()
    
    # Store pipeline info
    active_pipelines[pipeline_id] = {
        "topic": topic,
        "status": "running",
        "started_at": datetime.now().isoformat(),
        "update_queue": update_queue,
        "result": None
    }
    
    # Run pipeline in background thread
    def run_pipeline_thread():
        try:
            monitor = WebMonitor(update_queue, log_level="INFO")
            orchestrator = NewsOrchestrator(monitor=monitor)
            
            result = orchestrator.run_pipeline(topic=topic, save_to_file=True)
            
            active_pipelines[pipeline_id]["result"] = result
            active_pipelines[pipeline_id]["status"] = "completed" if result["success"] else "failed"
            active_pipelines[pipeline_id]["completed_at"] = datetime.now().isoformat()
            
        except Exception as e:
            active_pipelines[pipeline_id]["status"] = "failed"
            active_pipelines[pipeline_id]["error"] = str(e)
            active_pipelines[pipeline_id]["completed_at"] = datetime.now().isoformat()
            update_queue.put({
                "type": "error",
                "message": f"Pipeline failed: {str(e)}",
                "timestamp": datetime.now().isoformat()
            })
    
    thread = threading.Thread(target=run_pipeline_thread)
    thread.daemon = True
    thread.start()
    
    return jsonify({
        "success": True,
        "pipeline_id": pipeline_id,
        "message": "Pipeline started"
    })


@app.route('/api/pipeline/<pipeline_id>/status', methods=['GET'])
def get_pipeline_status(pipeline_id):
    """Get pipeline status and updates"""
    if pipeline_id not in active_pipelines:
        return jsonify({
            "success": False,
            "error": "Pipeline not found"
        }), 404
    
    pipeline = active_pipelines[pipeline_id]
    
    # Collect all updates from queue
    updates = []
    while not pipeline["update_queue"].empty():
        try:
            updates.append(pipeline["update_queue"].get_nowait())
        except queue.Empty:
            break
    
    response = {
        "pipeline_id": pipeline_id,
        "topic": pipeline["topic"],
        "status": pipeline["status"],
        "started_at": pipeline["started_at"],
        "updates": updates
    }
    
    if pipeline["status"] in ["completed", "failed"]:
        response["completed_at"] = pipeline.get("completed_at")
        
        if pipeline["status"] == "completed" and pipeline.get("result"):
            result = pipeline["result"]
            response["result"] = {
                "success": result["success"],
                "final_article": result.get("final_article"),
                "metrics": result.get("metrics")
            }
        elif pipeline["status"] == "failed":
            response["error"] = pipeline.get("error", "Unknown error")
    
    return jsonify(response)


@app.route('/api/pipeline/<pipeline_id>', methods=['GET'])
def get_pipeline_result(pipeline_id):
    """Get final pipeline result"""
    if pipeline_id not in active_pipelines:
        return jsonify({
            "success": False,
            "error": "Pipeline not found"
        }), 404
    
    pipeline = active_pipelines[pipeline_id]
    
    if pipeline["status"] == "running":
        return jsonify({
            "success": False,
            "error": "Pipeline still running"
        }), 400
    
    if pipeline["status"] == "failed":
        return jsonify({
            "success": False,
            "error": pipeline.get("error", "Pipeline failed")
        }), 500
    
    result = pipeline.get("result")
    if not result:
        return jsonify({
            "success": False,
            "error": "No result available"
        }), 500
    
    return jsonify({
        "success": True,
        "pipeline_id": pipeline_id,
        "topic": pipeline["topic"],
        "article": result.get("final_article"),
        "metrics": result.get("metrics"),
        "completed_at": pipeline.get("completed_at")
    })


@app.route('/api/articles', methods=['GET'])
def list_articles():
    """List all generated articles"""
    output_dir = "output_articles"
    
    if not os.path.exists(output_dir):
        return jsonify({
            "success": True,
            "articles": []
        })
    
    articles = []
    for filename in os.listdir(output_dir):
        if filename.endswith('.txt'):
            filepath = os.path.join(output_dir, filename)
            stat = os.stat(filepath)
            
            # Read first few lines to get topic
            with open(filepath, 'r', encoding='utf-8') as f:
                first_line = f.readline().strip()
                topic = first_line.replace('TOPIC:', '').strip() if 'TOPIC:' in first_line else filename
            
            articles.append({
                "filename": filename,
                "topic": topic,
                "created_at": datetime.fromtimestamp(stat.st_ctime).isoformat(),
                "size": stat.st_size
            })
    
    # Sort by creation time, newest first
    articles.sort(key=lambda x: x['created_at'], reverse=True)
    
    return jsonify({
        "success": True,
        "articles": articles
    })


@app.route('/api/articles/<filename>', methods=['GET'])
def get_article(filename):
    """Get a specific article"""
    output_dir = "output_articles"
    filepath = os.path.join(output_dir, filename)
    
    if not os.path.exists(filepath):
        return jsonify({
            "success": False,
            "error": "Article not found"
        }), 404
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    return jsonify({
        "success": True,
        "filename": filename,
        "content": content
    })


# Serve React frontend in production
@app.route('/')
def serve_frontend():
    """Serve React frontend"""
    if os.path.exists(os.path.join(app.static_folder, 'index.html')):
        return send_from_directory(app.static_folder, 'index.html')
    else:
        return jsonify({
            "message": "Frontend not built. Run 'cd frontend && npm run build'",
            "api_docs": {
                "health": "GET /api/health",
                "config": "GET /api/config",
                "run_pipeline": "POST /api/pipeline/run",
                "get_status": "GET /api/pipeline/<id>/status",
                "get_result": "GET /api/pipeline/<id>",
                "list_articles": "GET /api/articles",
                "get_article": "GET /api/articles/<filename>"
            }
        })


@app.route('/<path:path>')
def serve_static(path):
    """Serve static files"""
    if os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    else:
        return send_from_directory(app.static_folder, 'index.html')


if __name__ == '__main__':
    try:
        print("=" * 60)
        print("🚀 Multi-Agent News Pipeline - Flask API Server")
        print("=" * 60)
        
        # Validate configuration
        Config.validate()
        print("✅ Configuration validated")
        
        print("\n📡 API Endpoints:")
        print("   - Health Check: http://localhost:5000/api/health")
        print("   - Run Pipeline: POST http://localhost:5000/api/pipeline/run")
        print("   - Frontend: http://localhost:5000")
        print("\n" + "=" * 60 + "\n")
        
        # Run Flask app
        app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)
        
    except Exception as e:
        print(f"❌ Failed to start server: {str(e)}")
        sys.exit(1)
