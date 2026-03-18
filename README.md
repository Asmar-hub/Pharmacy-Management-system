# Pharmacy Management System

A web-based application for managing pharmacy operations, built with Flask, SQLAlchemy, and MySQL.

## Features

- User Management
- Medicine Inventory
- Prescription Management
- Patient Records
- Billing
- Reports

## Setup

1. Install Python 3.8+
2. Install MySQL Server
3. The app uses SQLite by default for simplicity. To use MySQL, install MySQL Server, create database 'pharmacy_db', and update DATABASE_URL in `pharmacy_management/app.py` with your credentials.
4. Install dependencies: `py -m pip install -r requirements.txt`
5. Run: `py main.py`

## Requirements

- Python 3.8+
- MySQL Server
- Flask
- SQLAlchemy
- pymysql
- Flask-SQLAlchemy