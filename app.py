from flask import Flask

app = Flask(__name__)


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/students")
def list_students():
    return [{"id": 1, "name": "Sample Student"}]
