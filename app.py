from flask import Flask, render_template, request, redirect, url_for, flash, session
from sqlalchemy.orm import joinedload
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from .database import db
from .models import User, Medicine, Patient, Prescription, PrescriptionItem, Bill

app = Flask(__name__, template_folder='../templates')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pharmacy.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key'
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

with app.app_context():
    db.create_all()

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = db.session.query(User).filter_by(username=username).first()
        if not user:
            flash('User not found')
        elif user.password != password:
            flash('Wrong password')
        else:
            login_user(user)
            return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/')
@login_required
def index():
    medicines_count = db.session.query(Medicine).count()
    patients_count = db.session.query(Patient).count()
    return render_template('index.html', medicines_count=medicines_count, patients_count=patients_count)

@app.route('/users')
@login_required
def users():
    users = db.session.query(User).all()
    return render_template('users.html', users=users)

@app.route('/medicines')
@login_required
def medicines():
    medicines = db.session.query(Medicine).all()
    return render_template('medicines.html', medicines=medicines)

@app.route('/medicines/add', methods=['GET', 'POST'])
@login_required
def add_medicine():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        price = float(request.form['price'])
        stock = int(request.form['stock'])
        medicine = Medicine(name=name, description=description, price=price, stock=stock)
        db.session.add(medicine)
        db.session.commit()
        flash('Medicine added successfully')
        return redirect(url_for('medicines'))
    return render_template('add_medicine.html')

@app.route('/medicines/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_medicine(id):
    medicine = db.session.get(Medicine, id)
    if request.method == 'POST':
        medicine.name = request.form['name']
        medicine.description = request.form['description']
        medicine.price = float(request.form['price'])
        medicine.stock = int(request.form['stock'])
        db.session.commit()
        flash('Medicine updated successfully')
        return redirect(url_for('medicines'))
    return render_template('edit_medicine.html', medicine=medicine)

@app.route('/medicines/delete/<int:id>')
@login_required
def delete_medicine(id):
    medicine = db.session.get(Medicine, id)
    db.session.delete(medicine)
    db.session.commit()
    flash('Medicine deleted successfully')
    return redirect(url_for('medicines'))

@app.route('/patients')
@login_required
def patients():
    patients = db.session.query(Patient).all()
    return render_template('patients.html', patients=patients)

@app.route('/prescriptions')
@login_required
def prescriptions():
    prescriptions = db.session.query(Prescription).options(joinedload(Prescription.patient)).all()
    return render_template('prescriptions.html', prescriptions=prescriptions)

@app.route('/bills')
@login_required
def bills():
    bills = db.session.query(Bill).all()
    return render_template('bills.html', bills=bills)

@app.route('/reports')
@login_required
def reports():
    total_medicines = db.session.query(Medicine).count()
    low_stock_medicines = db.session.query(Medicine).filter(Medicine.stock < 10).count()
    total_stock_value = db.session.query(db.func.sum(Medicine.price * Medicine.stock)).scalar() or 0
    total_patients = db.session.query(Patient).count()
    total_prescriptions = db.session.query(Prescription).count()
    total_bills_amount = db.session.query(db.func.sum(Bill.total_amount)).scalar() or 0
    recent_prescriptions = db.session.query(Prescription).options(joinedload(Prescription.patient)).order_by(Prescription.date.desc()).limit(5).all()
    return render_template('reports.html', total_medicines=total_medicines, low_stock_medicines=low_stock_medicines, total_stock_value=total_stock_value, total_patients=total_patients, total_prescriptions=total_prescriptions, total_bills_amount=total_bills_amount, recent_prescriptions=recent_prescriptions)

@app.route('/populate')
def populate():
    if not db.session.query(User).first():
        db.session.add(User(username='admin', password='admin', role='admin'))
        db.session.add(Medicine(name='Paracetamol', description='Pain reliever', price=5.0, stock=100))
        db.session.add(Patient(name='John Doe', age=30, contact='1234567890', address='123 Main St'))
        patient = db.session.query(Patient).filter_by(name='John Doe').first()
        prescription = Prescription(patient=patient, doctor_name='Dr. Smith')
        db.session.add(prescription)
        medicine = db.session.query(Medicine).filter_by(name='Paracetamol').first()
        db.session.add(PrescriptionItem(prescription=prescription, medicine=medicine, quantity=10))
        db.session.add(Bill(prescription=prescription, total_amount=50.0))
        db.session.commit()
    return "Sample data added. <a href='/'>Go back</a>"

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)