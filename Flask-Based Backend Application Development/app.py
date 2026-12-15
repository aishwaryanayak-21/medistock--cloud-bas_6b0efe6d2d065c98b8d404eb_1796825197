import os
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template

from routes.auth_routes import auth
from routes.protected_routes import protected
from routes.medicine_routes import medicine
from services.auth_middleware import login_required

# Load environment variables
load_dotenv()

# Initialize Flask application
app = Flask(__name__)

# Session security configuration
app.secret_key = os.getenv("FLASK_SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("FLASK_SECRET_KEY is missing from .env")

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = False  # Local HTTP testing only

# Register authentication routes
app.register_blueprint(auth, url_prefix="/api/auth")
app.register_blueprint(protected, url_prefix="/api")
app.register_blueprint(medicine, url_prefix="/api")

# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to MediStock Backend!",
        "status": "Running successfully"
    })

# Registration Page
@app.route("/register-page", methods=["GET"])
def register_page():
    return render_template("register.html")

# Login Page
@app.route("/login-page", methods=["GET"])
def login_page():
    return render_template("login.html")

# Dashboard Page
@app.route("/dashboard", methods=["GET"])
@login_required
def dashboard():
    return render_template("dashboard.html")

# Add Medicine Page
@app.route("/add-medicine", methods=["GET"])
@login_required
def add_medicine_page():
    return render_template("add_medicine.html")

# Inventory Management Page
@app.route("/inventory", methods=["GET"])
@login_required
def inventory_page():
    return render_template("inventory.html")

# Edit Medicine Page
@app.route("/edit-medicine/<medicine_id>", methods=["GET"])
@login_required
def edit_medicine_page(medicine_id):
    return render_template("edit_medicine.html")


# Run application
if __name__ == "__main__":
    app.run(debug=True)
