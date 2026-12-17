from pathlib import Path
from flask import Flask, render_template, jsonify

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

@app.route("/")
def index():
    images = [
        f"mem{i}.svg"
        for i in range(1, 10)
        if (BASE_DIR / "static" / "img" / f"mem{i}.svg").exists()
    ]

    return render_template("index.html", images=images)


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(debug=True)
