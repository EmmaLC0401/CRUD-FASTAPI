# 🚀 CRUD with FastAPI

This project is a **REST API** developed with **FastAPI** that implements **CRUD operations (Create, Read, Update, Delete)** using a modular architecture, data validation with **Pydantic**, and a clear separation of responsibilities.

It is designed as a solid foundation for modern, scalable, and easy-to-maintain backend projects.

---

## 📌 Main Features

- ⚡ FastAPI (high performance)
- 📦 Modular architecture (routers, schemas, models)
- ✅ Data validation with Pydantic
- 🔁 Full CRUD operations
- 📚 Automatic documentation with Swagger and ReDoc
- 🧱 Clean and scalable code structure

---

## 🗂️ Project Structure

```text
CRUD-FASTAPI/
│
├── main.py              # Application entry point
├── requirements.txt     # Project dependencies
│
├── config/              # General configuration (DB, environment variables, etc.)
│
├── model/               # Database models (ORM)
│
├── schema/              # Pydantic schemas (validation and serialization)
│
├── router/              # API routes/endpoints
│
└── .gitignore
```

### 📄 Folder Description

- **main.py**  
  Initializes the FastAPI application and registers routers.

- **config/**  
  Contains project configuration such as database connections and environment settings.

- **model/**  
  Defines database models (usually with SQLAlchemy).

- **schema/**  
  Defines Pydantic schemas for request and response validation.

- **router/**  
  Contains API endpoints organized by resource.

---

## ⚙️ Prerequisites

- Python **3.9+**
- pip
- Virtual environment (recommended)

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/CRUD-FASTAPI.git
cd CRUD-FASTAPI
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Start the development server with:

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

---

## 📖 Automatic Documentation

FastAPI provides interactive API documentation out of the box:

- **Swagger UI:**  
  👉 http://127.0.0.1:8000/docs

- **ReDoc:**  
  👉 http://127.0.0.1:8000/redoc

---

## 🔁 CRUD Operations

The API supports:

- ➕ Create records
- 📄 Read records
- ✏️ Update records
- ❌ Delete records

All operations follow RESTful best practices.

---

## 🧠 Technologies Used

- **FastAPI**
- **Pydantic**
- **Uvicorn**
- **Python**

---

## 📌 Future Improvements (Optional)

- 🔐 JWT Authentication
- 🐳 Docker support
- 🧪 Automated testing
- 📈 Pagination and filtering
- 🌐 Environment variables with `.env`

---

## 👨‍💻 Author

Developed by **Emmanuel Lara**  
💼 Academic / Practical FastAPI Project
