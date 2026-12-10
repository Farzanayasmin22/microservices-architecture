# Microservices-Based User, Product and Order Management System

## 📌 Project Overview

This project is a **microservices-based application** built using Python and FastAPI. It consists of three independent services: User Service, Product Service, and Order Service.

Each service is responsible for a specific business function and communicates with other services through REST APIs. The Order Service retrieves user and product information before creating an order and calculating its total price.

The project also incorporates application logging and Prometheus instrumentation to support debugging and performance monitoring.

## 🎯 Objectives

- Understand microservices architecture and service independence.
- Implement REST API communication between services.
- Perform CRUD-related operations for users, products, and orders.
- Validate requests and handle errors using FastAPI.
- Implement application logging for debugging and troubleshooting.
- Integrate Prometheus instrumentation for collecting API metrics.

## Technologies Used

- **Python** – Core programming language
- **FastAPI** – REST API development
- **Pydantic** – Request validation and response models
- **HTTPX** – Asynchronous HTTP communication between services
- **Uvicorn** – ASGI server
- **Python Logging** – Application event logging
- **Prometheus FastAPI Instrumentator** – API metrics instrumentation

## Project Architecture

The application contains three independent services.

### 1. User Service

Responsible for managing user information.

Features:
- Create users.
- Retrieve all users.
- Retrieve a user by ID.
- Validate duplicate email addresses.
- Log user-related activities and errors.

### 2. Product Service

Responsible for managing product information.

Features:
- Create products.
- Retrieve all products.
- Retrieve a product by ID.
- Validate product prices and stock values.
- Log product-related activities and errors.
- Expose API metrics for Prometheus.

### 3. Order Service

Responsible for creating and retrieving orders.

Features:
- Create orders for registered users and existing products.
- Communicate with User Service and Product Service through REST APIs.
- Validate user and product existence.
- Check product stock availability.
- Calculate the total order price.
- Handle service communication failures.
- Log order processing events and errors.
- Expose API metrics for Prometheus.

## 📂 Project Structure

```text
microservices_project/
│
├── user_service/
│   └── main.py
│
├── product_service/
│   └── main.py
│
├── order_service/
│   └── main.py
│
├── .env
├── venv/
└── README.md
```

*Note: The `.env` file is optional for the current in-memory implementation. Do not commit secrets or credentials to GitHub.*

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Visual Studio Code or another code editor
- Basic knowledge of Python and REST APIs

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
cd microservices_project
```

Replace the placeholder with your actual GitHub repository URL.

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\
