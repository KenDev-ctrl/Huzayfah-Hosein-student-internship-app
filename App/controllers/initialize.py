from App.database import db
from App.models import User, UserRole, Internship, ShortlistEntry

def initialize():
    from .user import create_user
    db.drop_all()
    db.create_all()

    # Create sample users of each role
    create_user('employer1', 'pass123', 'employer@company.com', 'EMPLOYER')
    create_user('staff1', 'pass123', 'staff@uni.edu', 'STAFF')
    create_user('student1', 'pass123', 'student1@student.edu', 'STUDENT')
    create_user('student2', 'pass123', 'student2@student.edu', 'STUDENT')

    db.session.commit()
    print("Database initialized with sample users")

def initialize_sample_data():
    db.drop_all()
    db.create_all()

    # Create comprehensive sample data
    from .user import create_user
    from .internship import create_internship, staff_shortlist, employer_respond

    # Create users
    users = [
        create_user('tech_corp', 'pass123', 'hr@techcorp.com', 'EMPLOYER'),
        create_user('startup_xyz', 'pass123', 'founder@xyz.com', 'EMPLOYER'),
        create_user('advisor1', 'pass123', 'advisor1@uni.edu', 'STAFF'),
        create_user('advisor2', 'pass123', 'advisor2@uni.edu', 'STAFF'),
        create_user('alex_jones', 'pass123', 'alex@student.edu', 'STUDENT'),
        create_user('sarah_li', 'pass123', 'sarah@student.edu', 'STUDENT'),
        create_user('mike_chen', 'pass123', 'mike@student.edu', 'STUDENT')
    ]

    db.session.commit()

    # Create internships
    internships = [
        create_internship(1, "Software Developer Intern", "Develop web applications using Python and React"),
        create_internship(1, "Data Science Intern", "Work with machine learning models and data analysis"),
        create_internship(2, "Marketing Intern", "Social media management and campaign planning")
    ]

    db.session.commit()

    # Create shortlist entries
    shortlists = [
        staff_shortlist(5, 1, 3),  # advisor1 shortlists alex_jones for software intern
        staff_shortlist(6, 1, 4),  # advisor2 shortlists sarah_li for software intern
        staff_shortlist(5, 2, 3),  # advisor1 shortlists alex_jones for data science intern
        staff_shortlist(7, 3, 4),  # advisor2 shortlists mike_chen for marketing intern
    ]

    db.session.commit()

    # Employer responses
    responses = [
        employer_respond(1, "ACCEPTED", "Excellent candidate!"),
        employer_respond(3, "PENDING"),
        employer_respond(4, "REJECTED", "Position filled")
    ]

    db.session.commit()

    return {
        'users': len([u for u in users if u]),
        'internships': len([i for i in internships if i]),
        'shortlists': len([s for s in shortlists if s]),
        'responses': len([r for r in responses if r])
    }