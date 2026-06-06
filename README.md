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


## Phase 3 - Data Querying and Visualization

This phase focuses on reading and displaying stored IoT data from the SQLite database using Python queries. Instead of only inserting data, this step demonstrates how information is retrieved and analyzed from multiple tables.

#### Users Table
- Retrieved all user records using SELECT queries

#### Devices Table
- Retrieved all devices with their status, location, and power levels

#### Sensor Readings Table
- Retrieved sensor data ordered by timestamp to simulate real-time monitoring (latest first)

#### Activity Logs Table
- Retrieved system activity history including initialization and user actions

### Purpose of This Phase

This phase introduces SQL data retrieval operations such as SELECT queries and ORDER BY sorting. It demonstrates how IoT systems extract meaningful information from stored data for monitoring and analysis.

---

## Phase 4 - Data Filtering and Conditional Queries

This phase introduces SQL filtering techniques to extract specific subsets of data instead of displaying entire tables. This simulates real-world IoT decision-making where only relevant conditions are monitored.

#### Active Users Filter
- Retrieved only users where `is_active = 1`

#### Device Status Filter
- Retrieved only devices with `status = 'ON'`

#### Power Level Filter
- Retrieved devices with power level above a defined threshold

#### Latest Sensor Reading
- Retrieved the most recent sensor entry using `ORDER BY` and `LIMIT`

#### Temperature Threshold Filter
- Retrieved sensor readings where temperature exceeded a defined value

### Purpose of This Phase

This phase demonstrates how SQL WHERE conditions, sorting, and limiting results are used in IoT systems to filter raw data into meaningful insights. These techniques are essential for building dashboards, alerts, and automation logic in real-world applications.