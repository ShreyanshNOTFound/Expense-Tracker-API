# 🌐 Expense Tracker API

This project reflects how real-world APIs are built and consumed. 
It is dedicated to backend developers and data scientists who want to present their backend services. 
The repository serves as a reference for building a strong foundation in modern backend development and deployment.

## ✨ Features
- **🗄️ PostgreSQL Database Integration**: Designed a dedicated database with multiple tables to store users and their expenses. This structure ensures that each user can easily access and traverse their expenses efficiently.

- **🔑 JWT Authentication**: Implemented secure `JWT-based authentication`, ensuring safe user access control and aligning with industry-standard security practices.

- **🔄 Alembic Setup**: Integrated `Alembic` for version-controlled schema migrations to manage database changes and handle schema updates safely.

- **🐳 Dockerized Environment**: Containerized the application using `Docker` to ensure consistent development, testing, and deployment across different systems.


## 💻 Tech Stack
Python, FastAPI, Pydantic, PostgreSQL, SQLAlchemy and Docker

## 🖥️ Run Locally

Clone the project

```bash
  git clone  https://github.com/ShreyanshNOTFound/Expense-Tracker-API
```
Install and activate virtual environment

```bash
  python -m venv .venv
  .venv\Scripts\activate.bat
```

Install dependencies

```bash
  pip install -r requirements.txt
```
Setup .env file

```bash
  DATABASE_HOSTNAME = localhost
  DATABASE_PORT = 5432
  DATABASE_PASSWORD = your_password
  DATABASE_NAME = your_database_name
  DATABASE_USERNAME = your_username (e.g., postgres)
  SECRET_KEY = 01d25e094faa6ca2986c818190b7a9563b93f7099f6f0f0caa6cf63b88e8d3e6
  ALGORITHM = HS256
  ACCESS_TOKEN_EXPIRY_MINUTES = 30
  API_DESCRIPTION = Expense-Tracker-API is a product-based backend application built with FastAPI that enables users to securely record and manage their daily expenses using a PostgreSQL database.
  API_VERSION = 1.0.0
```

Start the server

```bash
  uvicorn app.main:app --reload
```

## 🐳 Run using Docker
Write the following code in the Docker CLI

```bash
  docker pull docker5shreyanshkumar/expense-tracker-api:latest
  docker run -p 8000:8000 docker5shreyanshkumar/expense-tracker-api
```

Then open
```bash
  http://localhost:8000
```

You should check out the documentation before using the API.
## 📘 Documentation

To see the documentation run the application and use **/docs** or **/redoc** endpoint.

```bash
  http://URL:8000/docs
```
```bash
  http://URL:8000/redoc
```

## 📂 Folder Structure
    Expense Tracker API
    ├── alembic    
    ├── app
    │   ├── api
    │   │   └── routes
    │   │       ├── auth.py 
    │   │       ├── expense.py 
    │   │       └── user.py
    |   |
    │   ├── config
    │   │   └── config.py 
    │   │
    │   ├── models
    │   │   ├── models.py 
    │   │   └── enums.py 
    │   │
    │   ├── schemas 
    │   │   ├── request.py 
    │   │   └── response.py
    │   │
    │   ├── services
    │   │ 
    │   ├── utils 
    │   │   ├── constants.py
    │   │   └── functions.py
    │   │
    │   ├── db.py 
    │   ├── main.py 
    │   └── oauth2.py 
    │ 
    ├── .gitignore 
    ├── alembic.ini  
    ├── docker-compose.yml 
    ├── Dockerfile
    ├── LICENSE
    ├── README.md
    └── requirements.txt
  
## 📌 Upcoming Updates
- **📚 Learning Resources**: Adding repository links to my personal notes for learning `FastAPI` and `PostgreSQL`.

- **📊 Business Logic Separation**: Moving core business logic into a dedicated `services.py` file to keep routes clean and improve project structure.
 
## 👩‍💻 Authors
- [ShreyanshNOTFound](https://github.com/ShreyanshNOTFound)

## 🚀 About Me
Hi, everyone. I'm Shreyansh Kumar, an aspiring Data Scientist with expertise in Backend Development, API Development, and Databases. I build projects that are product-based and data-driven with the best industry standards and a production-ready environment.

## 📫 Support
If you encounter any issues or have feature requests, please open an issue on GitHub.
For other inquiries, email me at shreyansh4545kumar@yahoo.com or connect on [LinkedIn](https://www.linkedin.com/in/notshreyanshkumar).

