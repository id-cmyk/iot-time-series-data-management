# IoT Time-Series Data Management System

A Dockerized IoT sensor data management system integrating **InfluxDB,
PostgreSQL, FastAPI, and Grafana** to manage time-series sensor
measurements and provide user-specific sensor data retrieval through
subscriptions.

## Overview

This project was developed as part of the *Modern Databases & NoSQL*
course at OTH Amberg-Weiden.

The system focuses on managing smart-home sensor information and
allowing users to subscribe to specific sensors and retrieve customized
sensor measurements.

It combines a relational database for structured information with a
time-series database for sensor measurements. FastAPI provides the REST
API layer connecting these components.

## Key Features
| Feature | Description |
|---|---|
| **Sensor Management** | Create, retrieve, update, and delete sensor records. |
| **Subscription Management** | Maintain relationships between users and their subscribed sensors. |
| **Time-Series Storage** | Store sensor measurements in InfluxDB. |
| **User-Specific Retrieval** | Retrieve sensor information and measurements based on user subscriptions. |
| **Time-Range Queries** | Retrieve sensor measurements for configurable time intervals. |
| **Data Aggregation** | Calculate mean sensor values over specified intervals using Flux queries. |
| **API Authentication** | Protect FastAPI routes using HTTP Basic Authentication. |
| **Data Visualization** | Visualize sensor measurements and database information using Grafana. |
| **Containerized Deployment** | Run the application and supporting database services using Docker Compose. |

## Technology Stack

| Component | Technology |
|---|---|
| Backend API | Python, FastAPI |
| Data Validation | Pydantic |
| Relational Database | PostgreSQL |
| Time-Series Database | InfluxDB |
| Query Languages | SQL, Flux |
| Connection Pooling | psycopg_pool |
| Visualization | Grafana |
| Containerization | Docker, Docker Compose |
| Configuration | Environment variables, python-dotenv |

## System Architecture

The following diagram illustrates the main components and how they interact.

![System Architecture](docs/images/architecture-diagram.png)
The system uses two databases for different data management
requirements.

### PostgreSQL

Stores structured application information, including:

-   Users
-   Houses
-   Appliances
-   Sensors
-   User subscriptions

The relational structure connects users with the sensors they subscribe
to and maintains the relationships between houses, appliances, and
sensors.

### InfluxDB

Stores time-series sensor measurements.

Sensor measurements are associated with sensor identifiers, allowing the
application to retrieve measurements corresponding to specific sensors.

Flux queries are used for time-range filtering and aggregation.

### FastAPI

Acts as the backend integration layer between PostgreSQL and InfluxDB.

It provides REST endpoints for CRUD operations, subscription-related
retrieval, and sensor measurement queries.

### Grafana

Provides visualization of sensor measurements and database information
for monitoring and validation.

## Database Design

-   PostgreSQL manages structured entities and subscription
    relationships.
-   InfluxDB stores time-series measurements.
-   Sensor identifiers provide the connection between subscription
    records and time-series measurements.

## Implemented Queries

The project includes queries for:
1.  Retrieving sensor measurements associated with a specific user
    through their subscriptions.
2.  Counting the number of sensors associated with a specific house.
3.  Retrieving sensor information associated with a particular user.
4.  Retrieving sensor measurements over a specified time range.
5.  Calculating mean sensor values over configurable intervals.

## Project Setup
### Prerequisites

-   Python
-   Docker Desktop
-   Docker Compose

### 1. Clone the repository

``` bash
git clone https://github.com/id-cmyk/iot-time-series-data-management.git
cd iot-time-series-data-management
```

### 2. Configure environment variables

Create your local `.env` file using the example configuration:

``` powershell
Copy-Item .env.example .env
```

Update the environment variables with your local database credentials
and connection settings.

### 3. Install Python dependencies

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 4. Start the services

Run Docker Compose in Docker desktop:

``` powershell
docker compose up -d --build
```

### 5. Access the services

Once the containers are running, access the services using the host
ports configured in `docker-compose.yml`.

The original project used these ports. Customize it for your personal setup:
-   InfluxDB: `8086`
-   PostgreSQL: `5432`
-   Grafana: `8000`

Check your current Docker Compose configuration for the actual host port
mappings. The FastAPI documentation is available at `/docs` on the
configured API address and port.

## Screenshots

### FastAPI Swagger UI and API Endpoints
![FastAPI Swagger UI](docs/images/swagger-api.jpg)

### Grafana Sensor Data Visualization
![Grafana Dashboard](docs/images/grafana-dashboard.jpg)

### Complex Query Results
#### 1. **Number of sensor subscriptions for a given user**
![Sensor count for user](docs/images/sensor-count-for-user.jpg)

#### 2. **Sensor types subscribed to by a user**
![Sensor types for user](docs/images/sensors-types-user.jpg)

#### 3. **Subscribed sensor details for a user**
![Subscribed sensor details](docs/images/sensor-detail-for-user.png)

## Future Improvements

The following improvements were identified during the project:
-   Integrating Redis caching to improve data retrieval performance.
-   Implementing threshold-based alerts for subscribed sensor values.
These are proposed future improvements and are not part of the
documented implemented functionality.

## Project Context
Developed as an individual work package for the *Modern Databases &
NoSQL* course at OTH Amberg-Weiden.

**Author:** Ishara Dissanayake
**Project Report:** *Time-Series Data Management System for Sensor
Subscriptions* (January 2024)
