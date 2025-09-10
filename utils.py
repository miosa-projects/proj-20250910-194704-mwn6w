```python
"""
Utility helpers
"""
from flask import jsonify, Response

def success(data, status=200):
    return jsonify({"status": "success", "data": data}), status

def fail(message, status=400):
    return jsonify({"status": "error", "message": message}), status
```