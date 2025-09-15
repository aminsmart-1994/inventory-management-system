import logging
import json
from pythonjsonlogger import jsonlogger

class StructuredLogger:
    def __init__(self):
        self.logger = logging.getLogger("uvicorn")
        self.logger.setLevel(logging.INFO)
        
        # JSON Formatter
        formatter = jsonlogger.JsonFormatter(
            '%(asctime)s %(levelname)s %(message)s %(module)s %(funcName)s'
        )
        
        # Handler
        handler = logging.StreamHandler()
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
    
    def log_request(self, request, response, processing_time):
        log_data = {
            "type": "request",
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "processing_time": processing_time,
            "client_ip": request.client.host if request.client else None
        }
        self.logger.info("HTTP Request", extra=log_data)

logger = StructuredLogger()