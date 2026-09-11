# Healthcare Backend API

This project is a backend API for managing patients, doctors, and their assignments. It was built as part of the WhatBytes Backend Developer Intern assignment.

The API provides user authentication, patient management, doctor management, and patient-doctor mapping using Django REST Framework and PostgreSQL.

## Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- Django REST Framework Simple JWT
- python-dotenv
- psycopg2

## Main Features

- User registration and login
- JWT based authentication
- Create, view, update and delete patients
- Create, view, update and delete doctors
- Assign doctors to patients
- View doctors assigned to a particular patient
- Remove a doctor-patient assignment
- Basic input validation
- PostgreSQL database integration
- Environment variables for database credentials and secret key
- Protected APIs that require authentication

## Project Structure

 
WhatBytes Internship Assignment/
│
├── accounts/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── patients/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── doctors/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── mappings/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
 `

## Getting Started

### 1. Clone the repository

 
git clone https://github.com/Jaypethad9/WhatBytes-Internship-Assignment.git
cd WhatBytes-Healthcare-Backend
 

### 2. Create a virtual environment

On Windows:

 
python -m venv venv
 

Activate it:

 
venv\Scripts\activate
 

### 3. Install the required packages

 
pip install -r requirements.txt
 

### 4. Set up PostgreSQL

Create a PostgreSQL database for the project.

For example:

 
Database name: healthcare_db
Username: postgres
Host: localhost
Port: 5432
 

### 5. Configure environment variables

Create a `.env` file in the project root.

Use `.env.example` as a reference.

Example:

SECRET_KEY=your-secret-key
DEBUG=True

DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your-postgresql-password
DB_HOST=localhost
DB_PORT=5432
 

The `.env` file should not be committed to GitHub.

### 6. Run database migrations

 
python manage.py migrate
 

### 7. Start the development server

 
python manage.py runserver
 

The API will then be available at:

 
http://127.0.0.1:8000/
 

## Authentication

The API uses JWT authentication.

First, create an account using the registration endpoint. Then log in to receive an access token.

For protected endpoints, add the access token to the request header:

 
Authorization: Bearer <access_token>
 

The access token should be used for requests that require authentication.

## API Endpoints

### Authentication

| Method | Endpoint              | Purpose                  |
| ------ | --------------------- | ------------------------ |
| POST   | `/api/auth/register/` | Create a new user        |
| POST   | `/api/auth/login/`    | Login and get JWT tokens |

### Patients

| Method | Endpoint              | Purpose                                    |
| ------ | --------------------- | ------------------------------------------ |
| POST   | `/api/patients/`      | Create a patient                           |
| GET    | `/api/patients/`      | Get patients created by the logged-in user |
| GET    | `/api/patients/<id>/` | Get one patient                            |
| PUT    | `/api/patients/<id>/` | Update a patient                           |
| DELETE | `/api/patients/<id>/` | Delete a patient                           |

### Doctors

| Method | Endpoint             | Purpose         |
| ------ | -------------------- | --------------- |
| POST   | `/api/doctors/`      | Create a doctor |
| GET    | `/api/doctors/`      | Get all doctors |
| GET    | `/api/doctors/<id>/` | Get one doctor  |
| PUT    | `/api/doctors/<id>/` | Update a doctor |
| DELETE | `/api/doctors/<id>/` | Delete a doctor |

### Patient-Doctor Mappings

| Method | Endpoint                      | Purpose                                          |
| ------ | ----------------------------- | ------------------------------------------------ |
| POST   | `/api/mappings/`              | Assign a doctor to a patient                     |
| GET    | `/api/mappings/`              | Get all mappings available to the logged-in user |
| GET    | `/api/mappings/<patient_id>/` | Get doctors assigned to a patient                |
| DELETE | `/api/mappings/<id>/`         | Remove a patient-doctor mapping                  |

## Request Examples

### Register a User

**POST**

 
/api/auth/register/
 

Request body:

 json
{
    "name": "Rahul Sharma",
    "email": "rahul@example.com",
    "password": "Password123"
}
 

A successful request creates the user account.

### Login

**POST**

 
/api/auth/login/
 

Request body:

 json
{
    "email": "rahul@example.com",
    "password": "Password123"
}
 

The response contains an access token and a refresh token.

### Create a Patient

**POST**

 
/api/patients/
 

Request body:

 json
{
    "name": "Rahul Patient",
    "age": 28,
    "gender": "Male",
    "address": "Pune, Maharashtra",
    "medical_history": "No major medical history"
}
 

The patient is automatically linked to the authenticated user who created it.

### Create a Doctor

**POST**

 
/api/doctors/
 

Request body:

 json
{
    "name": "Dr. Anjali Shah",
    "specialization": "General Physician",
    "email": "anjali.shah@example.com",
    "phone": "9876543210"
}
 

### Assign a Doctor to a Patient

**POST**

 
/api/mappings/
 

Request body:

 json
{
    "patient": 2,
    "doctor": 2
}
 

This creates an assignment between the selected patient and doctor.

### Get a Patient's Doctor Mappings

**GET**

 
/api/mappings/2/
 

This returns the doctor mappings associated with patient ID `2`.

### Delete a Mapping

**DELETE**

 
/api/mappings/3/
 

Here, `3` represents the mapping ID, not the patient or doctor ID.

## Validation

Some basic validation has been added to the API.

* Email addresses are validated by the serializers.
* User email addresses must be unique.
* Doctor email addresses must be unique.
* Passwords must be at least 8 characters long.
* Patient age cannot be greater than 120.
* Empty doctor names are rejected.
* The same doctor cannot be assigned to the same patient more than once.
* Patients can only be accessed by the user who created them.

## Security

Authentication is required for the patient, doctor, and mapping APIs.

JWT authentication is handled using Django REST Framework Simple JWT.

The custom user model uses email as the login field, and passwords are stored using Django's built-in password hashing system.

Database credentials and the Django secret key are stored in environment variables instead of being written directly in the source code.

The `.env` file is excluded from Git using `.gitignore`.

## Database

PostgreSQL is used as the database for this project.

The main database models are:

* User
* Patient
* Doctor
* Mapping

A patient belongs to the user who created the patient.

A mapping connects one patient with one doctor.

Duplicate patient-doctor mappings are prevented at the database level.

## Testing

The API endpoints were tested using Postman.

The following flows were tested:

- User registration
- User login
- JWT authentication
- Patient creation
- Patient listing
- Patient details
- Patient update
- Patient deletion
- Doctor creation
- Doctor listing
- Doctor details
- Doctor update
- Doctor deletion
- Doctor-patient mapping creation
- Mapping listing
- Getting mappings for a specific patient
- Mapping deletion
- Invalid patient age
- Short password validation
- Missing authentication
- Duplicate user email
- Duplicate doctor email
- Duplicate patient-doctor mapping

The Django project was also checked using:

 
python manage.py check
 

and the database migrations were verified using:

 
python manage.py showmigrations
 

## Environment Variables

The project uses the following environment variables:

| Variable      | Description              |
| ------------- | ------------------------ |
| `SECRET_KEY`  | Django secret key        |
| `DEBUG`       | Django debug setting     |
| `DB_NAME`     | PostgreSQL database name |
| `DB_USER`     | PostgreSQL username      |
| `DB_PASSWORD` | PostgreSQL password      |
| `DB_HOST`     | PostgreSQL host          |
| `DB_PORT`     | PostgreSQL port          |

Do not commit the actual `.env` file or database password to the repository.

## Notes

This project is intended as a backend API and does not include a frontend application.

Postman can be used to interact with and test the API endpoints.

For protected endpoints, a valid JWT access token must be included in the request.

## Author

Jay Pethad

