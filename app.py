from flask import Flask, render_template
from labs.lab1.routes import lab1_bp
from labs.lab2.routes import lab2_bp
from labs.lab3.routes import lab3_bp
from labs.lab4.routes import lab4_bp
from labs.lab5.routes import lab5_bp
from labs.lab6.routes import lab6_bp
from labs.lab7.routes import lab7_bp
from db import db

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///lab.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(lab1_bp)
app.register_blueprint(lab2_bp)
app.register_blueprint(lab3_bp)
app.register_blueprint(lab4_bp)
app.register_blueprint(lab5_bp)
app.register_blueprint(lab6_bp)
app.register_blueprint(lab7_bp)

with app.app_context():
    db.create_all()

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)