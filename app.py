from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from controllers.book_controller import book_bp
from models import db

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///library.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(book_bp)

if __name__ == "__main__":
    app.run(debug=True)
