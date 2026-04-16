from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)

from models import *

def create_app():
    db.create_all()
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)