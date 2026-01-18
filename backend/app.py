from flask import Flask, request, jsonify, redirect, url_for
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_socketio import SocketIO
from werkzeug.security import generate_password_hash, check_password_hash
import psutil
import random
import datetime

# Initialize Flask app
app = Flask(__name__)
CORS(app, supports_credentials=True)

# Database setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cybersentinel.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'mysecret'

db = SQLAlchemy(app)

# Models for User and Threat Logs
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True)
    email = db.Column(db.String(120), unique=True)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(20), default='User')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
        
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class ThreatLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.String(64))
    severity = db.Column(db.String(20))
    description = db.Column(db.String(256))
    attack_type = db.Column(db.String(64))
    source_ip = db.Column(db.String(50))
    predicted_risk = db.Column(db.String(20))

# Login Manager setup
login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# SocketIO setup for real-time metrics
socketio = SocketIO(app, cors_allowed_origins="*")

def get_system_metrics():
    cpu = psutil.cpu_percent(interval=None)
    memory = psutil.virtual_memory().percent
    return {"cpu": cpu, "memory": memory, "timestamp": datetime.datetime.utcnow().isoformat()}

@socketio.on('connect')
def on_connect():
    print("Client connected for system metrics...")
    def send_metrics():
        while True:
            metrics = get_system_metrics()
            socketio.emit('system_metrics', metrics)
            socketio.sleep(5)
    socketio.start_background_task(send_metrics)

# Routes for threat logs and API
@app.route('/api/threats', methods=['GET'])
def get_threats():
    threats = ThreatLog.query.all()
    threat_list = [{
        'id': t.id, 'timestamp': t.timestamp, 'severity': t.severity,
        'description': t.description, 'attack_type': t.attack_type,
        'source_ip': t.source_ip, 'predicted_risk': t.predicted_risk
    } for t in threats]
    return jsonify(threat_list)

@app.route('/api/threats', methods=['POST'])
def add_threat():
    data = request.json
    risk_levels = ['Low', 'Medium', 'High']
    predicted_risk = random.choice(risk_levels)
    
    new_threat = ThreatLog(
        timestamp=data.get('timestamp', datetime.datetime.utcnow().isoformat()),
        severity=data.get('severity', 'Unknown'),
        description=data.get('description', ''),
        attack_type=data.get('attack_type', 'Unknown'),
        source_ip=data.get('source_ip', '0.0.0.0'),
        predicted_risk=predicted_risk
    )
    db.session.add(new_threat)
    db.session.commit()
    return jsonify({'message': 'Threat added successfully', 'predicted_risk': predicted_risk}), 201

# ------------------------------
# Run the application
# ------------------------------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Create database tables if they don't exist
    socketio.run(app, debug=True)
