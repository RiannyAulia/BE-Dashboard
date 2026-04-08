from flask import Flask
from config import Config
from database.mongo import init_mongo
from routes.dashboard import dashboard_bp
import threading
from services.background_updater import start_background_updater

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    init_mongo(app)
    app.register_blueprint(dashboard_bp)

    threading.Thread(
        target=start_background_updater,
        daemon=True
    ).start()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
