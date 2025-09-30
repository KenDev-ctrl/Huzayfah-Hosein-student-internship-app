from App.models import User, UserRole
from App.database import db

def create_user(username, password, email, role):
    
    try:
        user_role = UserRole[role.upper()]
    except KeyError:
        return None

    existing_user = User.query.filter_by(username=username).first()
    if existing_user:
        return None

    new_user = User(
        username=username,
        email=email,
        role=user_role,
        password=password
    )

    db.session.add(new_user)
    db.session.commit()
    return new_user

def get_user_by_username(username):
    return User.query.filter_by(username=username).first()

def get_user(id):
    return User.query.get(id)

def get_all_users():
    return User.query.all()

def get_all_users_json():
    users = User.query.all()
    if not users:
        return []
    return [user.get_json() for user in users]

def get_users_by_role(role):
    try:
        user_role = UserRole[role.upper()]
        return User.query.filter_by(role=user_role).all()
    except KeyError:
        return []

def update_user(id, username):
    user = get_user(id)
    if user:
        user.username = username
        db.session.add(user)
        db.session.commit()
        return user
    return None

def delete_user(id):
    user = get_user(id)
    if user:
        db.session.delete(user)
        db.session.commit()
        return True
    return False