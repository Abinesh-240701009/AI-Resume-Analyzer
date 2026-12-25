from flask import Flask, render_template
from config import Config
from extensions import db, bcrypt, login_manager

# Import Models
from models.user import User
from models.resume import Resume

# Import Blueprints
from routes.auth import auth
from routes.dashboard import dashboard
from routes.resume import resume

# Create Flask App
app = Flask(__name__)

# Load Configuration
app.config.from_object(Config)

# Initialize Extensions
db.init_app(app)
bcrypt.init_app(app)
login_manager.init_app(app)

# Register Blueprints
app.register_blueprint(auth)
app.register_blueprint(dashboard)
app.register_blueprint(resume)

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# Create Database Tables
with app.app_context():
    db.create_all()

# Run Application
if __name__ == "__main__":
    app.run()