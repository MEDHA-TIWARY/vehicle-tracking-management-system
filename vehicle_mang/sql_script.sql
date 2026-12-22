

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