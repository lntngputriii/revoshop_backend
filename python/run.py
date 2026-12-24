
from flask import Flask, jsonify
from flask_migrate import Migrate
from sqlalchemy import text

from python.config import Config
from python.models import db
from python.routes import routes


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate = Migrate(app, db)

# Register routes blueprint
app.register_blueprint(routes)


@app.get("/")
def health_check():
    with db.engine.connect() as conn:
        result = conn.execute(text("SELECT 1")).scalar()

    return jsonify({"status": "ok", "db_check": result}), 200


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
