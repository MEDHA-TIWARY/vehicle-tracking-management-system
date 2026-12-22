from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector
from mysql.connector import Error
from functools import wraps
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
import json

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev_secret_key')

# Database configuration
db_config = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'vehicle_tracking_system')
}

def get_db_connection():
    """Create and return database connection"""
    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except Error as e:
        print(f"Database connection error: {e}")
        return None

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ============== AUTHENTICATION ROUTES ==============

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute('SELECT * FROM users WHERE username = %s', (username,))
                user = cursor.fetchone()
                
                if user and check_password_hash(user['password'], password):
                    session['user_id'] = user['user_id']
                    session['username'] = user['username']
                    return redirect(url_for('dashboard'))
                else:
                    return render_template('login.html', error='Invalid username or password')
            except Error as e:
                return render_template('login.html', error=f'Database error: {e}')
            finally:
                cursor.close()
                conn.close()
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if password != confirm_password:
            return render_template('register.html', error='Passwords do not match')
        
        if len(password) < 6:
            return render_template('register.html', error='Password must be at least 6 characters')
        
        hashed_password = generate_password_hash(password)
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute('INSERT INTO users (username, password) VALUES (%s, %s)',
                             (username, hashed_password))
                conn.commit()
                return redirect(url_for('login'))
            except Error as e:
                if 'Duplicate entry' in str(e):
                    return render_template('register.html', error='Username already exists')
                return render_template('register.html', error=f'Error: {e}')
            finally:
                cursor.close()
                conn.close()
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ============== DASHBOARD ROUTE ==============

@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db_connection()
    stats = {}
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT COUNT(*) as count FROM vehicles')
            stats['vehicles'] = cursor.fetchone()['count']
            
            cursor.execute('SELECT COUNT(*) as count FROM drivers')
            stats['drivers'] = cursor.fetchone()['count']
            
            cursor.execute('SELECT COUNT(*) as count FROM routes')
            stats['routes'] = cursor.fetchone()['count']
            
            cursor.execute('SELECT COUNT(*) as count FROM reports')
            stats['reports'] = cursor.fetchone()['count']
        except Error as e:
            print(f"Error fetching stats: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('dashboard.html', stats=stats)

# ============== VEHICLE MANAGEMENT ROUTES ==============

@app.route('/vehicles')
@login_required
def vehicles_list():
    conn = get_db_connection()
    vehicles = []
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM vehicles')
            vehicles = cursor.fetchall()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('vehicles.html', vehicles=vehicles)

@app.route('/vehicles/add', methods=['GET', 'POST'])
@login_required
def add_vehicle():
    if request.method == 'POST':
        model = request.form.get('model')
        vehicle_no = request.form.get('vehicle_no')
        color = request.form.get('color')
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute('INSERT INTO vehicles (model, vehicle_no, color) VALUES (%s, %s, %s)',
                             (model, vehicle_no, color))
                conn.commit()
                return redirect(url_for('vehicles_list'))
            except Error as e:
                return render_template('add_vehicle.html', error=f'Error: {e}')
            finally:
                cursor.close()
                conn.close()
    
    return render_template('add_vehicle.html')

@app.route('/vehicles/edit/<int:vehicle_id>', methods=['GET', 'POST'])
@login_required
def edit_vehicle(vehicle_id):
    conn = get_db_connection()
    
    if request.method == 'POST':
        model = request.form.get('model')
        vehicle_no = request.form.get('vehicle_no')
        color = request.form.get('color')
        
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute('UPDATE vehicles SET model=%s, vehicle_no=%s, color=%s WHERE vehicle_id=%s',
                             (model, vehicle_no, color, vehicle_id))
                conn.commit()
                cursor.close()
                conn.close()
                return redirect(url_for('vehicles_list'))
            except Error as e:
                return render_template('edit_vehicle.html', error=f'Error: {e}', vehicle_id=vehicle_id)
    
    vehicle = None
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM vehicles WHERE vehicle_id = %s', (vehicle_id,))
            vehicle = cursor.fetchone()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('edit_vehicle.html', vehicle=vehicle)

@app.route('/vehicles/delete/<int:vehicle_id>')
@login_required
def delete_vehicle(vehicle_id):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute('DELETE FROM vehicles WHERE vehicle_id = %s', (vehicle_id,))
            conn.commit()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return redirect(url_for('vehicles_list'))

# ============== DRIVER MANAGEMENT ROUTES ==============

@app.route('/drivers')
@login_required
def drivers_list():
    conn = get_db_connection()
    drivers = []
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM drivers')
            drivers = cursor.fetchall()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('drivers.html', drivers=drivers)

@app.route('/drivers/add', methods=['GET', 'POST'])
@login_required
def add_driver():
    conn = get_db_connection()
    vehicles = []
    
    if request.method == 'POST':
        driver_name = request.form.get('driver_name')
        contact_no = request.form.get('contact_no')
        carno_assigned = request.form.get('carno_assigned')
        
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute('INSERT INTO drivers (driver_name, contact_no, carno_assigned) VALUES (%s, %s, %s)',
                             (driver_name, contact_no, carno_assigned))
                conn.commit()
                cursor.close()
                conn.close()
                return redirect(url_for('drivers_list'))
            except Error as e:
                return render_template('add_driver.html', error=f'Error: {e}', vehicles=vehicles)
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT vehicle_no FROM vehicles')
            vehicles = cursor.fetchall()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('add_driver.html', vehicles=vehicles)

@app.route('/drivers/edit/<int:driver_id>', methods=['GET', 'POST'])
@login_required
def edit_driver(driver_id):
    conn = get_db_connection()
    vehicles = []
    
    if request.method == 'POST':
        driver_name = request.form.get('driver_name')
        contact_no = request.form.get('contact_no')
        carno_assigned = request.form.get('carno_assigned')
        
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute('UPDATE drivers SET driver_name=%s, contact_no=%s, carno_assigned=%s WHERE driver_id=%s',
                             (driver_name, contact_no, carno_assigned, driver_id))
                conn.commit()
                cursor.close()
                conn.close()
                return redirect(url_for('drivers_list'))
            except Error as e:
                return render_template('edit_driver.html', error=f'Error: {e}', driver_id=driver_id, vehicles=vehicles)
    
    driver = None
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM drivers WHERE driver_id = %s', (driver_id,))
            driver = cursor.fetchone()
            
            cursor.execute('SELECT vehicle_no FROM vehicles')
            vehicles = cursor.fetchall()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('edit_driver.html', driver=driver, vehicles=vehicles)

@app.route('/drivers/delete/<int:driver_id>')
@login_required
def delete_driver(driver_id):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute('DELETE FROM drivers WHERE driver_id = %s', (driver_id,))
            conn.commit()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return redirect(url_for('drivers_list'))

# ============== ROUTE MANAGEMENT ROUTES ==============

@app.route('/routes')
@login_required
def routes_list():
    conn = get_db_connection()
    routes = []
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM routes')
            routes = cursor.fetchall()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('routes.html', routes=routes)

@app.route('/routes/add', methods=['GET', 'POST'])
@login_required
def add_route():
    if request.method == 'POST':
        source = request.form.get('source')
        destination = request.form.get('destination')
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute('INSERT INTO routes (source, destination) VALUES (%s, %s)',
                             (source, destination))
                conn.commit()
                cursor.close()
                conn.close()
                return redirect(url_for('routes_list'))
            except Error as e:
                return render_template('add_route.html', error=f'Error: {e}')
    
    return render_template('add_route.html')

@app.route('/routes/edit/<int:route_id>', methods=['GET', 'POST'])
@login_required
def edit_route(route_id):
    conn = get_db_connection()
    
    if request.method == 'POST':
        source = request.form.get('source')
        destination = request.form.get('destination')
        
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute('UPDATE routes SET source=%s, destination=%s WHERE route_id=%s',
                             (source, destination, route_id))
                conn.commit()
                cursor.close()
                conn.close()
                return redirect(url_for('routes_list'))
            except Error as e:
                return render_template('edit_route.html', error=f'Error: {e}', route_id=route_id)
    
    route = None
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM routes WHERE route_id = %s', (route_id,))
            route = cursor.fetchone()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('edit_route.html', route=route)

@app.route('/routes/delete/<int:route_id>')
@login_required
def delete_route(route_id):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute('DELETE FROM routes WHERE route_id = %s', (route_id,))
            conn.commit()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return redirect(url_for('routes_list'))

# ============== LOCATION TRACKING ROUTES ==============

@app.route('/locations')
@login_required
def locations_list():
    conn = get_db_connection()
    locations = []
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM locations ORDER BY timestamp DESC LIMIT 100')
            locations = cursor.fetchall()
            # Convert datetime objects to strings for JSON serialization
            for loc in locations:
                if isinstance(loc['timestamp'], datetime):
                    loc['timestamp'] = loc['timestamp'].strftime('%Y-%m-%d %H:%M:%S')
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('locations.html', locations=locations)

@app.route('/api/add-location', methods=['POST'])
def add_location():
    """API endpoint to add vehicle location"""
    data = request.get_json()
    vehicle_no = data.get('vehicle_no')
    latitude = data.get('latitude')
    longitude = data.get('longitude')
    
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO locations (vehicle_no, latitude, longitude) VALUES (%s, %s, %s)',
                         (vehicle_no, latitude, longitude))
            conn.commit()
            cursor.close()
            conn.close()
            return jsonify({'success': True, 'message': 'Location added successfully'})
        except Error as e:
            return jsonify({'success': False, 'message': f'Error: {e}'})
    
    return jsonify({'success': False, 'message': 'Database connection failed'})

@app.route('/api/get-locations/<vehicle_no>')
@login_required
def get_vehicle_locations(vehicle_no):
    """API endpoint to get recent locations of a vehicle"""
    conn = get_db_connection()
    locations = []
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM locations WHERE vehicle_no = %s ORDER BY timestamp DESC LIMIT 50',
                         (vehicle_no,))
            locations = cursor.fetchall()
            # Convert datetime to string
            for loc in locations:
                if isinstance(loc['timestamp'], datetime):
                    loc['timestamp'] = loc['timestamp'].strftime('%Y-%m-%d %H:%M:%S')
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return jsonify(locations)
# ============== ASSIGNMENT ROUTES ==============

@app.route('/assignments')
@login_required
def assignments_list():
    conn = get_db_connection()
    assignments = []
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('''SELECT a.*, v.vehicle_no, d.driver_name, r.source, r.destination 
                            FROM assignments a 
                            JOIN vehicles v ON a.vehicle_no = v.vehicle_no
                            JOIN drivers d ON a.driver_id = d.driver_id
                            JOIN routes r ON a.route_id = r.route_id''')
            assignments = cursor.fetchall()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('assignments.html', assignments=assignments)

@app.route('/assignments/add', methods=['GET', 'POST'])
@login_required
def add_assignment():
    conn = get_db_connection()
    vehicles = []
    drivers = []
    routes = []
    
    if request.method == 'POST':
        vehicle_no = request.form.get('vehicle_no')
        driver_id = request.form.get('driver_id')
        route_id = request.form.get('route_id')
        
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute('INSERT INTO assignments (vehicle_no, driver_id, route_id) VALUES (%s, %s, %s)',
                             (vehicle_no, driver_id, route_id))
                conn.commit()
                cursor.close()
                conn.close()
                return redirect(url_for('assignments_list'))
            except Error as e:
                return render_template('add_assignment.html', error=f'Error: {e}', 
                                     vehicles=vehicles, drivers=drivers, routes=routes)
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT vehicle_no FROM vehicles')
            vehicles = cursor.fetchall()
            
            cursor.execute('SELECT driver_id, driver_name FROM drivers')
            drivers = cursor.fetchall()
            
            cursor.execute('SELECT route_id, source, destination FROM routes')
            routes = cursor.fetchall()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('add_assignment.html', vehicles=vehicles, drivers=drivers, routes=routes)

@app.route('/assignments/delete/<int:assignment_id>')
@login_required
def delete_assignment(assignment_id):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute('DELETE FROM assignments WHERE assignment_id = %s', (assignment_id,))
            conn.commit()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return redirect(url_for('assignments_list'))

# ============== REPORT ROUTES ==============

@app.route('/reports')
@login_required
def reports_list():
    conn = get_db_connection()
    reports = []
    
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute('SELECT * FROM reports ORDER BY report_date DESC')
            reports = cursor.fetchall()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return render_template('reports.html', reports=reports)

@app.route('/reports/add', methods=['GET', 'POST'])
@login_required
def add_report():
    if request.method == 'POST':
        report_date = request.form.get('report_date')
        status = request.form.get('status')
        
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            try:
                cursor.execute('INSERT INTO reports (report_date, status) VALUES (%s, %s)',
                             (report_date, status))
                conn.commit()
                cursor.close()
                conn.close()
                return redirect(url_for('reports_list'))
            except Error as e:
                return render_template('add_report.html', error=f'Error: {e}')
    
    return render_template('add_report.html')

@app.route('/reports/delete/<int:report_id>')
@login_required
def delete_report(report_id):
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute('DELETE FROM reports WHERE report_id = %s', (report_id,))
            conn.commit()
        except Error as e:
            print(f"Error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    return redirect(url_for('reports_list'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
