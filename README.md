# Employee Management System

## Project Description
The Employee Management System is a backend application developed using FastAPI and PostgreSQL. It helps manage employee details and upload employee profile images using Cloudinary.

## Technologies Used
- Python
- FastAPI
- PostgreSQL
- Cloudinary
- Python-dotenv
- Uvicorn
- Git and GitHub

## Project Structure
```text
Employee-Management-System/
│
├── main.py
├── database.py
├── schemas.py
├── cloudinary_config.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Folder
```bash
cd Employee-Management-System
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file and add your Cloudinary and PostgreSQL credentials.

### 5. Run the Application
```bash
python -m uvicorn main:app --reload --port 9000
```

## API Documentation

Open Swagger UI:

http://127.0.0.1:9000/docs

## Features
- Add new employee details
- View all employees
- Get employee details by ID
- Search employees
- Update employee details
- Delete employee details
- Upload employee profile images using Cloudinary
- Store employee information in PostgreSQL

## Cloudinary Integration
Cloudinary is used to upload and store employee profile images. The uploaded image URL is stored in the PostgreSQL database.

## Security
- Environment variables are used to store credentials.
- `.env` file is excluded from Git tracking.
- API secrets are not exposed publicly.

## Author
Harshitha