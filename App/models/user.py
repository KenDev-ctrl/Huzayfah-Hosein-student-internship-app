from werkzeug.security import check_password_hash, generate_password_hash
from App.database import db
from enum import Enum

class UserRole(Enum):
    EMPLOYER = "EMPLOYER"
    STAFF = "STAFF"
    STUDENT = "STUDENT"

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username =  db.Column(db.String(20), nullable=False, unique=True)
    password = db.Column(db.String(256), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    role = db.Column(db.Enum(UserRole), nullable=False)

    def __init__(self, username, password, email, role):
        self.username = username
        self.email = email
        self.role = role
        self.set_password(password)

    def get_json(self):
        return{
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role.value
        }

    def set_password(self, password):
        """Create hashed password."""
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        """Check hashed password."""
        return check_password_hash(self.password, password)

    def __repr__(self):
        return f'<User {self.id} - {self.username} ({self.role.value})>'


    internships_created = db.relationship('Internship', backref='creator', lazy=True)

    shortlists_as_staff = db.relationship('ShortlistEntry', foreign_keys='ShortlistEntry.staff_id', backref='staff', lazy=True)
    shortlists_as_student = db.relationship('ShortlistEntry', foreign_keys='ShortlistEntry.student_id', backref='student', lazy=True)

