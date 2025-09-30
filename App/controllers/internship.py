from App.models import Internship, ShortlistEntry, User, UserRole
from App.database import db
from datetime import datetime

def create_internship(employer_id, title, description):
    
    employer = User.query.get(employer_id)
    if not employer or employer.role != UserRole.EMPLOYER:
        return None

    internship = Internship(
        title=title,
        description=description,
        employer_id=employer_id
    )

    db.session.add(internship)
    db.session.commit()
    return internship

def staff_shortlist(student_id, internship_id, staff_id):
    
    staff = User.query.get(staff_id)
    if not staff or staff.role != UserRole.STAFF:
        return None

    
    student = User.query.get(student_id)
    if not student or student.role != UserRole.STUDENT:
        return None

    
    internship = Internship.query.get(internship_id)
    if not internship:
        return None

    
    existing_entry = ShortlistEntry.query.filter_by(
        student_id=student_id,
        internship_id=internship_id
    ).first()

    if existing_entry:
        return existing_entry

    # Create shortlist entry
    entry = ShortlistEntry(
        student_id=student_id,
        internship_id=internship_id,
        staff_id=staff_id
    )

    db.session.add(entry)
    db.session.commit()
    return entry

def employer_respond(entry_id, status, note=""):
    entry = ShortlistEntry.query.get(entry_id)
    if not entry:
        return None

    
    try:
        entry.status = ShortlistEntry.Status[status.upper()]
        entry.note = note
        entry.responded_at = datetime.utcnow()
        db.session.commit()
        return entry
    except KeyError:
        return None

def get_student_shortlists(student_id):
    return ShortlistEntry.query.filter_by(student_id=student_id).all()

def get_internship_by_id(internship_id):
    return Internship.query.get(internship_id)

def get_all_internships():
    return Internship.query.all()

def get_employer_internships(employer_id):
    return Internship.query.filter_by(employer_id=employer_id).all()