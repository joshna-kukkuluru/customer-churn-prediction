from flask import Flask
from routes import api
from utils import log_message
from config import FLASK_DEBUG, FLASK_PORT

app = Flask(__name__)

app.register_blueprint(api)


@app.before_request
def before_request():
    log_message("info", "Request received")

@app.after_request
def after_request(response):
    log_message("info", f"Response sent: {response.status}")
    return response
if __name__ == "__main__":
    log_message(
        "info",
        f"Application Started on Port {FLASK_PORT}"
    )

    app.run(
        host="0.0.0.0",
        port=FLASK_PORT,
        debug=FLASK_DEBUG,
        use_reloader=False
    )