#!/usr/bin/env python3
"""
Database initialization script for Vehicle Tracking Management System
This script creates the database and all necessary tables.
Run this script before starting the Flask application.
"""

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_NAME = os.getenv('DB_NAME', 'vehicle_tracking_system')

def create_database():
    """Create the vehicle tracking database and all tables"""
    
    try:
        # Connect to MySQL server (without specifying database)
        print("Connecting to MySQL server...")
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cursor = conn.cursor()
        
        # Create database
        print(f"Creating database '{DB_NAME}'...")
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cursor.execute(f"USE {DB_NAME}")
        
        # Create users table
        print("Creating 'users' table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) NOT NULL UNIQUE,
                password VARCHAR(255) NOT NULL
            )
        """)
        
        # Create vehicles table
        print("Creating 'vehicles' table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vehicles (
                vehicle_id INT AUTO_INCREMENT PRIMARY KEY,
                model VARCHAR(100),
                vehicle_no VARCHAR(20) UNIQUE,
                color VARCHAR(30)
            )
        """)
        
        # Create drivers table
        print("Creating 'drivers' table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS drivers (
                driver_id INT AUTO_INCREMENT PRIMARY KEY,
                driver_name VARCHAR(100),
                contact_no VARCHAR(15),
                carno_assigned VARCHAR(20),
                FOREIGN KEY (carno_assigned) REFERENCES vehicles(vehicle_no)
            )
        """)
        
        # Create routes table
        print("Creating 'routes' table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS routes (
                route_id INT AUTO_INCREMENT PRIMARY KEY,
                source VARCHAR(100),
                destination VARCHAR(100)
            )
        """)
        
        # Create locations table
        print("Creating 'locations' table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS locations (
                location_id INT AUTO_INCREMENT PRIMARY KEY,
                vehicle_no VARCHAR(20),
                latitude DECIMAL(10,6),
                longitude DECIMAL(10,6),
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (vehicle_no) REFERENCES vehicles(vehicle_no)
            )
        """)
        
        # Create reports table
        print("Creating 'reports' table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS reports (
                report_id INT AUTO_INCREMENT PRIMARY KEY,
                report_date DATE,
                status VARCHAR(50)
            )
        """)
        
        # Create assignments table
        print("Creating 'assignments' table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS assignments (
                assignment_id INT AUTO_INCREMENT PRIMARY KEY,
                vehicle_no VARCHAR(20),
                driver_id INT,
                route_id INT,
                FOREIGN KEY (vehicle_no) REFERENCES vehicles(vehicle_no),
                FOREIGN KEY (driver_id) REFERENCES drivers(driver_id),
                FOREIGN KEY (route_id) REFERENCES routes(route_id)
            )
        """)
        
        # Commit changes
        conn.commit()
        print("\n✅ Database and all tables created successfully!")
        print(f"Database Name: {DB_NAME}")
        print("Tables created:")
        print("  - users")
        print("  - vehicles")
        print("  - drivers")
        print("  - routes")
        print("  - locations")
        print("  - reports")
        print("  - assignments")
        
    except Error as e:
        if "already exists" in str(e):
            print(f"✅ Database '{DB_NAME}' already exists!")
        else:
            print(f"❌ Error: {e}")
            return False
            
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
    
    return True

def main():
    print("=" * 50)
    print("Vehicle Tracking System - Database Setup")
    print("=" * 50)
    print(f"\nConnecting to MySQL at {DB_HOST}...")
    print(f"Using database: {DB_NAME}\n")
    
    if create_database():
        print("\n" + "=" * 50)
        print("Setup complete! You can now run the Flask app.")
        print("=" * 50)
        return 0
    else:
        print("\n" + "=" * 50)
        print("Setup failed! Please check your MySQL connection.")
        print("=" * 50)
        return 1

if __name__ == "__main__":
    exit(main())
