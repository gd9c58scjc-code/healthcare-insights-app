from json import load
from pathlib import Path

from flask import Flask, render_template


app = Flask(__name__)
PROJECT_ROOT = Path(__file__).parent
SUMMARY_PATH = PROJECT_ROOT / "data" / "summary.json"


def load_summary():
    "Load the completed analysis exported by the notebook."
    with SUMMARY_PATH.open("r", encoding="utf-8") as file:
        return load(file)


@app.route("/")
def home():
    summary = load_summary()
    return render_template(
        "index.html",
        page_title=summary["project_title"],
        summary=summary,
    )


@app.route("/findings")
def findings():
    summary = load_summary()
    return render_template(
        "findings.html",
        page_title="Key Findings",
        summary=summary,
    )


@app.route("/api/summary")
def api_summary():
    # Returning a dictionary makes Flask send it as a JSON response.
    return load_summary()


if __name__ == "__main__":
    app.run(debug=True)
