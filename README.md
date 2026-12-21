# Healthcare Backend API

**WhatBytes internship assignment** · Django REST Framework · PostgreSQL · JWT

Register a user, create patient and doctor records, then link doctors to patients through a REST API. Use fictional records for local development.

[Setup](#local-setup) · [Endpoints](#api-endpoints) · [Request examples](#request-examples)

## Local setup

```sh
git clone https://github.com/Jaypethad9/WhatBytes-Internship-Assignment.git
cd WhatBytes-Internship-Assignment
python -m venv .venv
```

Activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS and Linux. Create a PostgreSQL database and copy [.env.example](.env.example) to `.env`. Set a local secret key and provide the database name, user, password, host and port.

```sh
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Authentication

Use `http://127.0.0.1:8000` as the base URL. Register and sign in to obtain a token. Send `Authorization: Bearer <access_token>` on protected requests.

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

`POST /api/auth/register/`

Request body:

```json
{
    "name": "Rahul Sharma",
    "email": "rahul@example.com",
    "password": "Password123"
}
```

A successful request creates the user account.

### Login

`POST /api/auth/login/`

Request body:

```json
{
    "email": "rahul@example.com",
    "password": "Password123"
}
```

The response contains an access token and a refresh token.

### Create a Patient

`POST /api/patients/`

Request body:

```json
{
    "name": "Rahul Patient",
    "age": 28,
    "gender": "Male",
    "address": "Pune, Maharashtra",
    "medical_history": "No major medical history"
}
```

The patient is automatically linked to the authenticated user who created it.

### Create a Doctor

`POST /api/doctors/`

Request body:

```json
{
    "name": "Dr. Anjali Shah",
    "specialization": "General Physician",
    "email": "anjali.shah@example.com",
    "phone": "9876543210"
}
```

### Assign a Doctor to a Patient

`POST /api/mappings/`

Request body:

```json
{
    "patient": 2,
    "doctor": 2
}
```

This creates an assignment between the selected patient and doctor.

### Get a Patient's Doctor Mappings

`GET /api/mappings/2/`

This returns the doctor mappings associated with patient ID `2`.

### Delete a Mapping

`DELETE /api/mappings/3/`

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

`python manage.py check`

and the database migrations were verified using:

`python manage.py showmigrations`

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
