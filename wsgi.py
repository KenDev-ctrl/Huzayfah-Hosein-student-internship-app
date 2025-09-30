import click, pytest, sys
from flask.cli import with_appcontext, AppGroup

from App.database import db, get_migrate
from App.models import User
from App.main import create_app
from App.controllers import (create_user, get_all_users_json, get_all_users,
                             initialize, create_internship, staff_shortlist,
                             employer_respond, get_student_shortlists,
                             initialize_sample_data)

# This commands file allow you to create convenient CLI commands for testing controllers

app = create_app()
migrate = get_migrate(app)


# This command creates and initializes the database
@app.cli.command("init", help="Creates and initializes the database")
def init():
    initialize()
    print('database initialized')


@app.cli.command("init-data",
                 help="Resets database and inserts comprehensive sample data")
def init_data():
    data = initialize_sample_data()
    print("Database reset with sample data:", data)


'''
User Commands
'''

user_cli = AppGroup('user', help='User object commands')


@user_cli.command("create", help="Creates a user")
@click.argument("username")
@click.argument("email")
@click.argument("role")  # EMPLOYER, STAFF, or STUDENT
@click.argument("password", default="pass123")
def create_user_command(username, email, role, password):
    user = create_user(username, password, email, role)
    if user:
        print(f'User {username} created as {role}!')
    else:
        print(
            'Error creating user - username may already exist or role is invalid'
        )


@user_cli.command("list", help="Lists users in the database")
@click.argument("format", default="string")
def list_user_command(format):
    if format == 'string':
        users = get_all_users()
        for user in users:
            print(user)
    else:
        print(get_all_users_json())


app.cli.add_command(user_cli)
'''
Internship Platform Commands
'''

internship_cli = AppGroup('internship', help='Internship platform commands')


@internship_cli.command("create", help="Employer creates internship position")
@click.argument("employer_id", type=int)
@click.argument("title")
@click.argument("description")
def create_internship_command(employer_id, title, description):
    internship = create_internship(employer_id, title, description)
    if internship:
        print(f"Internship created: {internship}")
    else:
        print("Error: Invalid employer ID or internship data")


@internship_cli.command("shortlist",
                        help="Staff shortlists student for internship")
@click.argument("student_id", type=int)
@click.argument("internship_id", type=int)
@click.argument("staff_id", type=int)
def shortlist_student_command(student_id, internship_id, staff_id):
    entry = staff_shortlist(student_id, internship_id, staff_id)
    if entry:
        print(f"Student shortlisted: {entry}")
    else:
        print(
            "Error: Invalid student, staff, internship, or already shortlisted"
        )


@internship_cli.command(
    "respond", help="Employer responds to shortlist (ACCEPTED/REJECTED)")
@click.argument("entry_id", type=int)
@click.argument("status")  # ACCEPTED or REJECTED
@click.argument("note", default="")
def respond_shortlist_command(entry_id, status, note):
    entry = employer_respond(entry_id, status, note)
    if entry:
        print(f"Employer responded: {entry}")
    else:
        print("Error: Invalid entry ID or status")


@internship_cli.command("view-student",
                        help="Student views their shortlisted positions")
@click.argument("student_id", type=int)
def view_student_shortlists_command(student_id):
    entries = get_student_shortlists(student_id)
    if not entries:
        print("No shortlist entries found for this student.")
        return

    print(f"\nShortlisted positions for student {student_id}:")
    print("-" * 50)
    for entry in entries:
        internship = entry.internship
        print(f"Position: {internship.title}")
        print(f"Company: {internship.employer.username}")
        print(f"Status: {entry.status.value}")
        print(f"Note: {entry.note or 'No note'}")
        print(f"Shortlisted on: {entry.created_at}")
        if entry.responded_at:
            print(f"Responded on: {entry.responded_at}")
        print("-" * 30)


app.cli.add_command(internship_cli)
'''
Test Commands
'''

test = AppGroup('test', help='Testing commands')


@test.command("user", help="Run User tests")
@click.argument("type", default="all")
def user_tests_command(type):
    if type == "unit":
        sys.exit(pytest.main(["-k", "UserUnitTests"]))
    elif type == "int":
        sys.exit(pytest.main(["-k", "UserIntegrationTests"]))
    else:
        sys.exit(pytest.main(["-k", "App"]))


app.cli.add_command(test)
