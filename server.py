from pathlib import Path

from flask import Flask, abort, Response

app = Flask(__name__)


def load_env(name: str = "secure"):
    filepath = Path(__file__).parent / f"{name}.env"
    data = filepath.read_text("utf-8")
    pairs = dict(
        [
            tuple[str, str](pair.strip().replace(" = ", "=").split("=", 1))
            for pair in data.split("\n")
            if len(pair) > 0 and not pair.isspace() and pair[0] != "#"
        ]
    )
    return pairs


@app.route("/")
def root():
    return Response(
        '<h1 align="center">Page under construction</h1><hr>',
        503,
        mimetype="text/html",
    )


if __name__ == "__main__":
    app.run(debug=True)
