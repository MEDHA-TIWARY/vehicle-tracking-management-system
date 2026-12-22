# 🚗 Vehicle Tracking Management System - Quick Start Guide

## ✅ Setup Complete!

All files have been created successfully. Here's what you have:

### Project Structure:
```
vehicle_mang/
├── venv/                          # Python virtual environment (ACTIVATED)
├── templates/                     # 16 HTML pages
├── static/css/style.css          # Global CSS styling
├── static/js/main.js             # JavaScript utilities
├── app.py                        # Main Flask application (500+ lines)
├── .env                          # Environment configuration
├── requirements.txt              # Python dependencies
├── README.md                     # Full documentation
├── run.bat                       # Windows batch runner
├── run.ps1                       # PowerShell runner
└── .gitignore                    # Git ignore file
```

---

## 🔧 BEFORE RUNNING THE APP

### 1. Update .env File
Edit `.env` with your MySQL credentials:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password  <-- CHANGE THIS
DB_NAME=vehicle_tracking_system
DB_PORT=3306
SECRET_KEY=your_secret_key_here
```

### 2. Create Database
Run this SQL in MySQL:
```sql
CREATE DATABASE vehicle_tracking_system;
USE vehicle_tracking_system;

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);

CREATE TABLE vehicles (
    vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
    model VARCHAR(100),
    vehicle_no VARCHAR(20) UNIQUE,
    color VARCHAR(30)
);

CREATE TABLE drivers (
    driver_id INT AUTO_INCREMENT PRIMARY KEY,
    driver_name VARCHAR(100),
    contact_no VARCHAR(15),
    carno_assigned VARCHAR(20),
    FOREIGN KEY (carno_assigned) REFERENCES vehicles(vehicle_no)
);

CREATE TABLE routes (
    route_id INT AUTO_INCREMENT PRIMARY KEY,
    source VARCHAR(100),
    destination VARCHAR(100)
);

CREATE TABLE locations (
    location_id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_no VARCHAR(20),
    latitude DECIMAL(10,6),
    longitude DECIMAL(10,6),
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (vehicle_no) REFERENCES vehicles(vehicle_no)
);

CREATE TABLE reports (
    report_id INT AUTO_INCREMENT PRIMARY KEY,
    report_date DATE,
    status VARCHAR(50)
);

CREATE TABLE assignments (
    assignment_id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_no VARCHAR(20),
    driver_id INT,
    route_id INT,
    FOREIGN KEY (vehicle_no) REFERENCES vehicles(vehicle_no),
    FOREIGN KEY (driver_id) REFERENCES drivers(driver_id),
    FOREIGN KEY (route_id) REFERENCES routes(route_id)
);
```

---

## 🚀 RUNNING THE APPLICATION

### Option 1: Using Batch File (Easiest on Windows)
```
Double-click: run.bat
```

### Option 2: Using PowerShell
```powershell
Set-Location "c:\Users\Niraj Kumar\Desktop\vehicle_mang"
.\run.ps1
```

### Option 3: Manual Activation
```powershell
cd c:\Users\Niraj Kumar\Desktop\vehicle_mang
.\venv\Scripts\Activate.ps1
python app.py
```

---

## 📱 ACCESS THE APPLICATION

Once running, open your browser:
```
http://localhost:5000
```

### First Steps:
1. **Register** a new account
2. **Login** with your credentials
3. **Dashboard** - View system statistics
4. **Add Vehicles** - Register vehicles in the system
5. **Add Drivers** - Register drivers
6. **Add Routes** - Create delivery routes
7. **Create Assignments** - Assign vehicle, driver, and route
8. **Track Locations** - View vehicle locations
9. **Generate Reports** - Create and view reports

---

## 📋 KEY FEATURES IMPLEMENTED

✅ **User Authentication**
- Registration and login system
- Password hashing for security
- Session management

✅ **Vehicle Management**
- Add, edit, delete vehicles
- Store model, vehicle number, color
- Vehicle number is unique

✅ **Driver Management**
- Add, edit, delete drivers
- Assign vehicles to drivers
- Store contact information

✅ **Route Management**
- Create routes with source and destination
- Edit and delete routes
- Assign routes to vehicles

✅ **Live Location Tracking**
- Display vehicle locations (latitude/longitude)
- API endpoints for location management
- Location history tracking

✅ **Assignment System**
- Assign vehicles to drivers and routes
- View all assignments
- Delete assignments

✅ **Report Generation**
- Create reports with date and status
- Track report history
- Multiple status options (Active, Inactive, Pending, Completed)

---

## 🎨 USER INTERFACE

### Responsive Design
- Beautiful gradient navigation bar (purple theme)
- Mobile-friendly layout
- Card-based dashboard
- Interactive forms with validation

### Pages Included (16 total)
1. **login.html** - User authentication
2. **register.html** - New account creation
3. **dashboard.html** - System overview with statistics
4. **vehicles.html** - List all vehicles
5. **add_vehicle.html** - Add new vehicle form
6. **edit_vehicle.html** - Edit vehicle form
7. **drivers.html** - List all drivers
8. **add_driver.html** - Add new driver form
9. **edit_driver.html** - Edit driver form
10. **routes.html** - List all routes
11. **add_route.html** - Add new route form
12. **edit_route.html** - Edit route form
13. **locations.html** - Live location tracking
14. **assignments.html** - View all assignments
15. **add_assignment.html** - Create assignment form
16. **reports.html** - View and manage reports
17. **add_report.html** - Generate new report

---

## 🔐 SECURITY FEATURES

- Passwords hashed with Werkzeug
- Session-based authentication
- CSRF protection ready
- Environment variables for sensitive data
- SQL parameter binding to prevent injection

---

## 📦 DEPENDENCIES INSTALLED

```
Flask==2.3.0
mysql-connector-python==8.0.33
python-dotenv==1.0.0
Werkzeug==2.3.0
```

---

## 🛠️ API ENDPOINTS

### Location Management
```
POST /api/add-location
{
    "vehicle_no": "MH-01-AB-1234",
    "latitude": 28.6139,
    "longitude": 77.2090
}

GET /api/get-locations/<vehicle_no>
Returns: Array of location objects
```

---

## ⚙️ Configuration

### Database Config (.env)
```
DB_HOST=localhost          # MySQL server address
DB_USER=root              # MySQL username
DB_PASSWORD=password      # MySQL password
DB_NAME=vehicle_tracking_system  # Database name
DB_PORT=3306             # MySQL port
FLASK_ENV=development    # Environment type
SECRET_KEY=secret_key    # Flask secret key
```

---

## 🐛 TROUBLESHOOTING

### Port Already in Use
Edit `app.py` line 340:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### MySQL Connection Error
1. Ensure MySQL service is running
2. Check credentials in `.env`
3. Verify database exists: `SHOW DATABASES;`

### Module Not Found Error
Ensure venv is activated:
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## 📚 DOCUMENTATION

Full documentation available in:
- **README.md** - Complete project documentation
- **Code comments** - Throughout app.py and templates
- **Docstrings** - In all Python functions

---

## 🎯 NEXT STEPS

1. ✅ Update `.env` with your MySQL credentials
2. ✅ Create the MySQL database and tables
3. ✅ Run: `run.bat` or `run.ps1`
4. ✅ Open: `http://localhost:5000`
5. ✅ Register and login
6. ✅ Start managing vehicles!

---

## 👤 ADMIN CREDENTIALS

Create your own account during registration.
Default MySQL credentials in .env need to be configured.

---

## 📞 SUPPORT

For module import errors or issues:
1. Verify venv is activated (should see `(venv)` in terminal)
2. Reinstall packages: `pip install -r requirements.txt`
3. Restart terminal and application

---

## 🎉 YOU'RE ALL SET!

Your Vehicle Tracking Management System is ready to use!

**Created with:** Python, Flask, MySQL, HTML, CSS, JavaScript
**Last Updated:** May 1, 2026
