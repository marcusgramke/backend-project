import os
from project_app import create_app

config_name = os.getenv("FLASK_CONFIG", "dev")
app = create_app(config_name)

if __name__ == "__main__":
    app.run()
