from flask import Flask

from .inventory.route import all_blueprints
from .utils import db
from .utils.config import load_config
from .utils.errors import register_error_handlers
from .utils.json_provider import AppJSONProvider


def create_app(test_config=None):
    app = Flask(__name__)
    app.json = AppJSONProvider(app)
    if test_config is None:
        app.config["DB"] = load_config()["database"]
    else:
        app.config.update(test_config)

    app.teardown_appcontext(db.close_connection)
    register_error_handlers(app)
    for bp in all_blueprints:
        app.register_blueprint(bp)
    return app
