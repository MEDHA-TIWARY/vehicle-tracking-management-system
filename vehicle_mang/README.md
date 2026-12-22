# Vehicle Tracking Management System

A comprehensive web-based vehicle tracking system built with Flask, HTML, CSS, JavaScript, and MySQL.

## Features

- **Login & Authentication**: Secure user authentication using MySQL database
- **Vehicle Registration Module**: Add, edit, and delete vehicle records
- **Driver Management Module**: Manage driver information and assignments
- **Live Location Module**: Track vehicle locations in real-time
- **Route Management**: Create and manage delivery/travel routes
- **Report Generation**: Generate and track vehicle reports
- **Assignment Management**: Assign vehicles, drivers, and routes

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Database**: MySQL
- **Libraries**: Flask, mysql-connector-python, python-dotenv

## Project Structure

```
vehicle_mang/
├── venv/                    # Virtual environment
├── templates/               # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── vehicles.html
│   ├── add_vehicle.html
│   ├── edit_vehicle.html
│   ├── drivers.html
│   ├── add_driver.html
│   ├── edit_driver.html
│   ├── routes.html
│   ├── add_route.html
│   ├── edit_route.html
│   ├── locations.html
│   ├── assignments.html
│   ├── add_assignment.html
│   ├── reports.html
│   └── add_report.html
├── static/
│   ├── css/
│   │   └── style.css        # Global styles
│   └── js/
│       └── main.js          # JavaScript utilities
├── app.py                   # Main Flask application
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables
└── README.md               # This file
```

## Setup Instructions

### 1. Prerequisites
- Python 3.7 or higher
- MySQL Server installed and running
- pip (Python package manager)

### 2. Database Setup

Run the following SQL commands to create the database and tables:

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

### 3. Virtual Environment Setup

The virtual environment has already been created. To activate it:

**On Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Configure Environment Variables

Edit the `.env` file with your MySQL credentials:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=vehicle_tracking_system
DB_PORT=3306
FLASK_ENV=development
SECRET_KEY=your_secret_key_here
```

### 5. Install Dependencies

Dependencies have already been installed. If you need to reinstall:

```bash
pip install -r requirements.txt
```

## Running the Application

With the virtual environment activated:

```bash
python app.py
```

The application will start at `http://localhost:5000`

## Default Login

After creating a user account through the registration page, use those credentials to log in.

## Features Overview

### Dashboard
- View statistics of vehicles, drivers, routes, and reports
- Quick access buttons to main features

### Vehicle Management
- Add new vehicles with model, vehicle number, and color
- Edit vehicle information
- Delete vehicles

### Driver Management
- Add drivers with name, contact number, and assigned vehicle
- Edit driver details
- Delete driver records

### Route Management
- Create routes with source and destination
- Edit route information
- Delete routes

### Live Location Tracking
- View real-time vehicle locations
- Display latitude and longitude coordinates
- Track location history

### Assignments
- Assign vehicles to drivers
- Assign routes to vehicle-driver pairs
- View all active assignments

### Report Generation
- Create reports with date and status
- Track report history
- Generate system reports

## API Endpoints

### Location Management
- `POST /api/add-location` - Add a vehicle location
- `GET /api/get-locations/<vehicle_no>` - Get locations for a specific vehicle

## Important Notes

1. **Security**: Change the `SECRET_KEY` in the `.env` file for production
2. **Database**: Ensure MySQL is running before starting the application
3. **Passwords**: Passwords are hashed using Werkzeug security functions
4. **Locations**: Latitude and longitude are stored as decimal degrees

## Troubleshooting

### Database Connection Error
- Ensure MySQL is running
- Check credentials in `.env` file
- Verify database name is correct

### Port Already in Use
By default, Flask runs on port 5000. If the port is in use, modify `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Module Import Errors
Ensure virtual environment is activated and all packages are installed:
```bash
pip install -r requirements.txt
```

## Future Enhancements

- Integration with Google Maps API
- Email notifications
- Advanced analytics and reporting
- Mobile app development
- Real-time GPS tracking integration
- Fuel consumption tracking
- Maintenance scheduling

## License

This project is open-source and available for educational purposes.

## Support

For issues or questions, please refer to the documentation or create an issue in the project repository.
