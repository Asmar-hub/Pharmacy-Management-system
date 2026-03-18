from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Replace with your MySQL credentials
DATABASE_URL = 'mysql+pymysql://username:password@localhost/pharmacy_db'