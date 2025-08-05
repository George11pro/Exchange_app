from wsgiref.simple_server import make_server
from api.router import handle_request
from utils.logger import logger
from config import SERVER_PORT

if __name__ == "__main__":
    try:
        logger.info(f"Starting server on http://localhost:{SERVER_PORT}")
        with make_server("", SERVER_PORT, handle_request) as server:
            logger.info("Server is running...")
            server.serve_forever()
    except Exception as e:
        logger.exception(f"Failed to start server: {str(e)}")
print("Press Ctrl+C to stop the server.")