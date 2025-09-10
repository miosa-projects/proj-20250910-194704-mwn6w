```python
#!/usr/bin/env python3
"""
Simple RESTful Task Manager
Run: flask run --host=0.0.0.0 --port=8080
"""
import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from werkzeug.exceptions import BadRequest, NotFound
from models import db, Task
from routes import api
from utils import fail, success

def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI=os.getenv(
            "DATABASE_URL",
            "sqlite:///tasks.db"
        ),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SECRET_KEY=os.getenv("SECRET_KEY", "dev-secret")
    )

    db.init_app(app)
    with app.app_context():
        db.create_all()

    CORS(app)
    app.register_blueprint(api, url_prefix="/api/v1")
    return app

app = create_app()

@app.errorhandler(404)
def handle_404(err):
    return fail("Resource not found", 404)

@app.errorhandler(400)
def handle_400(err):
    return fail("Bad request", 400)

@app.route("/health")
def health():
    return success({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8080)))
```