# Day 6 - SQLite IoT Database Fundamentals

## Objective
Learn database fundamentals by designing and creating a structured SQLite database for a simulated IoT system.

## Description
This project introduces SQLite database design using a realistic IoT device management scenario. The database stores information about users, devices, sensor readings, and activity logs. The objective is to understand how structured data is organized and managed using multiple tables and different data types. These concepts form the foundation for future projects involving Arduino data logging, web applications, REST APIs, and smart home or industrial monitoring systems.

## Components Used
- Python 3
- SQLite3 (built into Python)

## Database Tables

### users
Stores user information.

### devices
Stores registered IoT devices.

### sensor_readings
Stores timestamped sensor measurements.

### activity_logs
Stores user and system activity history.

## Learning Outcomes
- Database design
- Table creation
- Data types
- CRUD operations
- Filtering and sorting
- Foundations for IoT data storage

## Notes
Future projects will connect Arduino sensor data directly into this database and later expose the information through APIs and web dashboards.

## Phase 2 - Sample Data Insertion

In this phase, sample IoT data was inserted into the SQLite database to simulate a real-world system with users, devices, sensor readings, and activity logs.

### Data Inserted

#### Users Table
- admin user (active system user)
- john user (normal user)

#### Devices Table
- Living Room Light (ON, power level 75)
- Bedroom Fan (OFF, power level 40)

#### Sensor Readings Table
- Temperature, humidity, and light level readings linked to devices

#### Activity Logs Table
- System initialization event
- User login event simulation

### Purpose of This Phase

This phase demonstrates how structured relational data is inserted into multiple tables in a database. It helps simulate how IoT systems continuously generate and store data from sensors and how users interact with devices over time.

This step prepares the foundation for SQL querying, data filtering, and later integration with REST APIs and web dashboards.