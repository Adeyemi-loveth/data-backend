##Add before_request and after_request hooks: log every request method, path, response time, status code
import time, logging
from flask import Flask, request, g

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.before_request
def start_timer():
    g.start_time = time.time()

@app.after_request
def log_request_info(response):
    if hasattr(g, 'start_time'):
        duration = time.time() - g.start_time
    else:
        duration = 0
    logger.info(
        f"{request.method} {request.path} "
        f"- Status: {response.status_code} "
        f"- Time: {duration:.4f}s"
    )
    return response

@app.route('/')
def index():
    return "Logging request info..."
if __name__ == '__main__':
    app.run(debug=True)
