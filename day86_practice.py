from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# 1. Initialize the Flask app (fixes the cut-off 'app Fl')
app = Flask(__name__)

# 2. Configure the database URI (required before initializing SQLAlchemy)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"

# 3. Initialize the SQLAlchemy extension
db = SQLAlchemy(app)
