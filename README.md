# 🛡️ Secure Cloud Record Keeping REST API

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0%2B-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)](https://www.sqlalchemy.org/)
[![JWT Auth](https://img.shields.io/badge/Auth-JWT%20Bearer%20%2B%20Bcrypt-black?style=for-the-badge)](https://jwt.io)
[![Test Suite](https://img.shields.io/badge/Tests-100%25%20Passing-success?style=for-the-badge)]()

Production-ready Cloud Record Keeping REST API engineered with **Python**, **FastAPI**, **SQLAlchemy ORM**, **JWT Bearer Token Authentication**, and **Bcrypt password hashing**. Includes interactive Swagger/OpenAPI documentation and automated test suites.

---

## 🏛️ System Architecture

```mermaid
flowchart TD
    Client[Client App / Swagger UI] -->|Authorization: Bearer <token>| Security[JWT Security Middleware]
    Security -->|Verify Signature & Expiration| Router[FastAPI REST Router]
    
    subgraph Auth Flow
        Router -->|POST /api/auth/register| Bcrypt[Bcrypt Password Hashing]
        Router -->|POST /api/auth/login| TokenGen[JWT Access Token Generator]
    end

    subgraph Protected CRUD Operations
        Router -->|POST /api/records| CreateRecord[Create Record]
        Router -->|GET /api/records| ListRecords[List User Records]
        Router -->|GET /api/records/{id}| GetRecord[Get Record by ID]
        Router -->|PUT /api/records/{id}| UpdateRecord[Update Record]
        Router -->|DELETE /api/records/{id}| DeleteRecord[Delete Record]
    end

    CreateRecord --> DB[(SQLAlchemy ORM / SQLite / PostgreSQL)]
    ListRecords --> DB
    GetRecord --> DB
    UpdateRecord --> DB
    DeleteRecord --> DB
```

---

## 🚀 Key Features

* **Stateless JWT Authentication:** OAuth2 Password Bearer flow with HS256 algorithm and customizable expiration windows.
* **Bcrypt Cryptographic Password Hashing:** Secure salting and hashing protecting against rainbow table and brute-force vulnerabilities.
* **Granular Multi-User Data Isolation:** Every record belongs to an authenticated `owner_id`. Users can only query, edit, or delete their own data.
* **Pydantic Validation:** Strict request/response schemas preventing malformed input or data leaks.
* **Interactive API Docs:** Auto-generated Swagger UI (`/docs`) and ReDoc (`/redoc`).
* **100% Automated Test Coverage:** Comprehensive test harness validating registration, token verification, route security guards, and CRUD lifecycles.

---

## 📋 API Endpoints

### 🔐 Authentication
| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/auth/register` | Register a new user account | No |
| `POST` | `/api/auth/login` | Authenticate with credentials and receive JWT | No |

### 📁 Record Management
| Method | Endpoint | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | API Health Check & Root Status | No |
| `POST` | `/api/records` | Create a new record | **Yes (Bearer)** |
| `GET` | `/api/records` | Retrieve all records for logged-in user | **Yes (Bearer)** |
| `GET` | `/api/records/{id}` | Retrieve a specific record by ID | **Yes (Bearer)** |
| `PUT` | `/api/records/{id}` | Update record fields | **Yes (Bearer)** |
| `DELETE` | `/api/records/{id}` | Permanently delete a record | **Yes (Bearer)** |

---

## 🛠️ Quick Start & Local Setup

### 1. Clone & Setup Environment
```bash
git clone https://github.com/Kosis0/RecordKeeperAPI.git
cd RecordKeeperAPI

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Development Server
```bash
uvicorn main:app --reload --port 8000
```
Open **http://127.0.0.1:8000/docs** in your browser to explore the interactive Swagger documentation.

### 3. Run Automated Test Suite
```bash
python test_api.py
```

---

## 🧑‍💻 Author
**Kosi Udeh (Udeh Kosisochukwu Emmanuel)**  
*Computer Science, Afe Babalola University (ABUAD)*
* **Portfolio:** [portfolio-lac-seven-pykd0ipign.vercel.app](https://portfolio-lac-seven-pykd0ipign.vercel.app)
* **GitHub:** [@Kosis0](https://github.com/Kosis0)
* **Email:** [kosiudeh627@gmail.com](mailto:kosiudeh627@gmail.com)
