
import os
from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import datetime

# --- App Configuration ---
app = Flask(__name__)
app.jinja_env.variable_start_string = '[['
app.jinja_env.variable_end_string = ']]'
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", os.urandom(24))
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///guesthouse.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# --- Database Models ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(50), nullable=False) # 管理員, 前台人員, 維修人員

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Room(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    room_name = db.Column(db.String(100), nullable=False)
    room_number = db.Column(db.String(20), unique=True, nullable=False)
    status = db.Column(db.String(50), default="可用") # 可用, 已佔用, 不可用
    capacity = db.Column(db.Integer, default=2)
    mattress_model = db.Column(db.String(100))
    linen_model = db.Column(db.String(100))

class Facility(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100))
    location = db.Column(db.String(100))
    maintenance_cycle = db.Column(db.Integer) # in days
    description = db.Column(db.Text)

class Plant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100))
    care_cycle = db.Column(db.Integer) # in days
    care_method = db.Column(db.String(200))
    status = db.Column(db.String(50), default="健康") # 健康, 需關注, 患病

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    type = db.Column(db.String(50), nullable=False) # 設施, 房間, 植栽
    due_date = db.Column(db.Date)
    status = db.Column(db.String(50), default="待辦") # 待辦, 進行中, 已完成, 已取消
    description = db.Column(db.Text)
    # Relationships
    room_id = db.Column(db.Integer, db.ForeignKey("room.id"))
    facility_id = db.Column(db.Integer, db.ForeignKey("facility.id"))
    plant_id = db.Column(db.Integer, db.ForeignKey("plant.id"))
    room = db.relationship("Room", backref="tasks")
    facility = db.relationship("Facility", backref="tasks")
    plant = db.relationship("Plant", backref="tasks")

class Setting(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(100), nullable=False)
    value = db.Column(db.String(200), nullable=False)

# --- Routes ---
@app.route("/")
def index():
    if "user_id" not in session:
        return redirect(url_for("login"))
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            session["user_id"] = user.id
            session["username"] = user.username
            session["role"] = user.role
            return redirect(url_for("index"))
        return render_template("login.html", error="無效的帳號或密碼")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# --- API Endpoints ---
@app.route("/api/dashboard")
def api_dashboard():
    # This is a mock implementation
    return jsonify({
        "date": datetime.date.today().strftime("%Y-%m-%d"),
        "weather": "晴朗, 28°C",
        "todayCheckIn": 5,
        "todayCheckOut": 3,
        "tomorrowCheckIn": 8,
        "maintenanceTotal": Task.query.filter_by(status="待辦", type="設施").count(),
        "plantCareTotal": Task.query.filter_by(status="待辦", type="植栽").count(),
    })

# (Add more API endpoints for Room, Facility, Plant, Task, User, Setting)


# --- Initialization ---
@app.cli.command("init-db")
def init_db_command():
    """Creates the database tables and initial data."""
    db.create_all()
    # Create default admin user
    if not User.query.filter_by(username="admin").first():
        admin = User(username="admin", role="管理員")
        admin.set_password("admin")
        db.session.add(admin)

    # Create other users
    if not User.query.filter_by(username="frontend").first():
        frontend_user = User(username="frontend", role="前台人員")
        frontend_user.set_password("123")
        db.session.add(frontend_user)

    if not User.query.filter_by(username="maintenance").first():
        maintenance_user = User(username="maintenance", role="維修人員")
        maintenance_user.set_password("123")
        db.session.add(maintenance_user)

    # (Add more initial data for rooms, facilities, etc.)

    db.session.commit()
    print("資料庫已初始化.")

if __name__ == "__main__":
    app.run(debug=True, port=5000)

# 確保 Gunicorn 可以找到 app 實例
if __name__ != "__main__":
    gunicorn_app = app
