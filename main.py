# Run with: uv run python main.py
from pharmacy_management.app import app

if __name__ == "__main__":
    with app.app_context():
        from pharmacy_management.database import db
        db.create_all()
        # Add sample data
        from pharmacy_management.models import User, Medicine, Patient, Prescription, PrescriptionItem, Bill
        if not db.session.query(User).first():
            admin = User(username='admin', password='admin', role='admin')
            db.session.add(admin)
            user = User(username='user', password='user123', role='user')
            db.session.add(user)
            medicine = Medicine(name='Paracetamol', description='Pain reliever', price=5.0, stock=100)
            db.session.add(medicine)
            patient = Patient(name='John Doe', age=30, contact='1234567890', address='123 Main St')
            db.session.add(patient)
            prescription = Prescription(patient=patient, doctor_name='Dr. Smith')
            db.session.add(prescription)
            item = PrescriptionItem(prescription=prescription, medicine=medicine, quantity=10)
            db.session.add(item)
            bill = Bill(prescription=prescription, total_amount=50.0)
            db.session.add(bill)
            db.session.commit()
    app.run(debug=True)