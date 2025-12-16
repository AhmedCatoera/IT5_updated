# SHS Student Registration System

A complete MVC-based student registration system built with PyQt6 and MySQL.

## Features

- **Student Registration**: Students can create accounts and submit documents
- **Registrar Management**: Registrars can approve or reject student registrations
- **Admin Dashboard**: Admins can manage accounts, view reports, and see graphs
- **Monthly Registration Graphs**: Line graph showing registration trends over time

## Project Structure

```
shs_registration/
├── models/          # Data models (MVC Model layer)
├── controllers/     # Business logic (MVC Controller layer)
├── views/           # UI components (MVC View layer)
├── db/              # Database connection and migrations
├── storage/         # Document storage
└── main.py          # Application entry point
```

## Setup Instructions

### 1. Database Setup

1. Make sure MySQL is running (XAMPP or standalone)
2. Run the migration script:
   ```bash
   mysql -u root -p < shs_registration/db/migrations.sql
   ```
   Or if no password:
   ```bash
   mysql -u root < shs_registration/db/migrations.sql
   ```

### 2. Configuration

Update `shs_registration/config.py` if needed:
```python
HOST = '127.0.0.1'
PORT = 3306
USER = 'root'
PASSWORD = ''  # Your MySQL password if set
DATABASE = 'shs_registration'
```

### 3. Install Dependencies

```bash
pip install PyQt6 mysql-connector-python bcrypt matplotlib pandas
```

### 4. Run the Application

**Option 1: Run as module**
```bash
python -m shs_registration
```

**Option 2: Run directly**
```bash
python shs_registration/main.py
```

## Default Login

- **Admin**: username: `admin`, password: `admin`

## User Roles

1. **Student**: Can register, upload documents, view their registration status
2. **Registrar**: Can view and approve/reject student registrations
3. **Admin**: Can manage registrar accounts, view reports, and see graphs

## Database Schema

The system uses the following main tables:
- `accounts` - User accounts
- `students` - Student profiles
- `registrars` - Registrar profiles
- `parents` - Parent/guardian information
- `documents` - Student documents
- `registration_records` - Registration submissions and status

## MVC Architecture

- **Models**: Handle all database operations (`models/`)
- **Controllers**: Handle business logic (`controllers/`)
- **Views**: Handle UI presentation (`views/`)

## Features

- ✅ Student account creation with document upload
- ✅ Registrar approval/rejection workflow
- ✅ Admin account management
- ✅ Comprehensive reports
- ✅ Monthly registration line graph
- ✅ CSV export functionality

## Notes

- Documents are stored in `shs_registration/storage/students/`
- The system uses bcrypt for password hashing
- All database operations use autocommit mode

