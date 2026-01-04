
# Expense Tracker API

The Expense Tracker API is a backend application built with FastAPI that allows users to securely record and manage their daily expenses. It provides well-structured REST endpoints for creating, updating, deleting, and retrieving expense records, with support for user-specific data handling and validation.

The project is designed to follow clean backend practices, including proper request validation, clear API documentation, and a scalable structure. It serves as a solid foundation for learning backend development and can be easily extended with authentication, databases, and deployment support.



## Features

- CRUD operations for expenses
- Interactive API documentation
- JSON-based data storage
- Docker support for easy development



## Authors

- [ShreyanshNOTFound](https://github.com/ShreyanshNOTFound)


## 🚀 About Me
Hi, I’m Shreyansh Kumar, a Python developer with a keen interest in exploring the data science domain. I enjoy building logical and efficient solutions, learning new technologies, and working on projects that involve data analysis and backend development.


## Run Locally

Clone the project

```bash
  git clone  https://github.com/ShreyanshNOTFound/Expense-Tracker-API
```


Install dependencies

```bash
  pip install -r requirements.txt
```

Start the server

```bash
  uvicorn app.main:app --reload
```
To build and run using Docker, write the following code in the Docker CLI

```bash
  docker pull docker5shreyanshkumar/expense-tracker-api:latest
  docker run -p 8000:8000 docker5shreyanshkumar/expense-tracker-api
```


## Tech Stack
Python, FastAPI, Pydantic, Uvicorn




## Support

For support, email shreyansh4545kumar@yahoo.com .
## Folder Structure
    Expense Tracker API
    ├── app
    │   ├── api
    │   │   └── routes
    │   │       └── routes.py
    │   ├── config
    │   │   └── config.py
    │   ├── schemas
    │   │   ├── expense_model_validator.py
    │   │   └── expense_model.py
    │   ├── services
    │   │   └── services.py 
    │   ├── utils
    │   │   ├── constants.py  
    │   │   └── validators.py   
    │   ├── database.py
    │   └── main.py           
    ├── data
    │   └── database.json  
    ├── .env
    ├── .gitignore
    ├── Dockerfile
    ├── LICENSE
    ├── README.md
    └── requirements.txt
    


## Endpoints Available
    Expense Tracker API
    ├── /docs
    ├── /
    ├── /about
    ├── /add_expense
    ├── /update_expense
    ├── /delete_expense
    ├── /get_expenses
    ├── /get_expense
    ├── /get_expenses_by_category
    ├── /get_expenses_by_date
    └── /health

You should check out the documentation before using the API.
## Documentation

To see the documentation run the program locally and use **/docs** endpoint.

```bash
  http://URL:8000/docs
```


## Improvements Needed
- Authentication & Authorization
- Replace JSON with a Real Database
- Frontend or Client Integration (Optional)