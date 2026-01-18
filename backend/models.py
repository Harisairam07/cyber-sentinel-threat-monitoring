from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String(50), nullable=False)  # Admin or User

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

class ThreatLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.String(50))
    severity = db.Column(db.String(20))
    description = db.Column(db.String(200))

def create_admin_user():
    # Check if an admin already exists
    if not User.query.first():
        admin = User(username='admin', email='admin@cybersentinel.com', role='Admin')
        admin.set_password('adminpassword')  # Set a default password for admin
        db.session.add(admin)
        db.session.commit()
