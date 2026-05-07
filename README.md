# Dynamic Services Listing with Django

A fully dynamic services website built with Django, SQLite, HTML, CSS, and JavaScript. Services are stored in the database and rendered on the frontend through live API requests with category filtering, search, pagination, caching, and dedicated details pages.

## Features

- Database-backed services catalog
- Dynamic services grid with responsive cards
- Single service detail page by slug
- REST-style JSON endpoints
- Category filtering
- Search functionality
- Pagination
- Loading and error states
- LocalStorage API caching for faster repeat visits
- Mobile-first responsive UI
- Django admin support for managing services
- Seed command for sample data

## Tech Stack

- Backend: Django
- Database: SQLite
- Frontend: HTML, CSS, JavaScript

## Project Structure

- `config/` - Django project settings and root URL configuration
- `services/` - App containing the model, views, URLs, admin, and seed command
- `templates/services/` - Services list and detail templates
- `static/services/` - CSS and JavaScript assets
- `db.sqlite3` - SQLite database file

## Getting Started

### 1. Activate the environment

If you are using the existing virtual environment:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
& .\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

Django is the only required package for this project.

```powershell
C:/Users/Admin/AppData/Local/Programs/Python/Python313/python.exe -m pip install django
```

### 3. Apply migrations

```powershell
C:/Users/Admin/AppData/Local/Programs/Python/Python313/python.exe manage.py makemigrations
C:/Users/Admin/AppData/Local/Programs/Python/Python313/python.exe manage.py migrate
```

### 4. Seed sample services

```powershell
C:/Users/Admin/AppData/Local/Programs/Python/Python313/python.exe manage.py seed_services
```

### 5. Run the development server

```powershell
C:/Users/Admin/AppData/Local/Programs/Python/Python313/python.exe manage.py runserver
```

Open:

- `http://127.0.0.1:8000/services/`
- `http://127.0.0.1:8000/api/services/`
- `http://127.0.0.1:8000/admin/`

## API Endpoints

### Get all active services

`GET /api/services/`

Optional query parameters:

- `category=web`
- `search=automation`
- `page=1`
- `page_size=6`

Example:

```text
/api/services/?category=Web&search=design&page=1&page_size=6
```

### Get a single service by slug

`GET /api/services/<slug>/`

Example:

```text
/api/services/web-platform-development/
```

## Frontend Routes

- `/services/` - Services listing page
- `/services/<slug>/` - Service details page

## Service Model Fields

The service table stores:

- `id`
- `title`
- `slug`
- `description`
- `details`
- `icon`
- `image_url`
- `category`
- `price`
- `status`
- `created_at`

## Admin Usage

Go to `/admin/` and log in with a superuser account to manage services.

Create a superuser if needed:

```powershell
C:/Users/Admin/AppData/Local/Programs/Python/Python313/python.exe manage.py createsuperuser
```

## Notes

- Only services with status set to `active` are returned by the API and shown on the frontend.
- The frontend caches API responses in `localStorage` for a short time to improve performance.
- Images in the sample data use remote URLs, so an internet connection is needed to preview them.

## Sample Data

The seed command adds example services for:

- Web
- AI
- Mobile
- Cloud

## Verification

The project has been checked with Django migrations and system validation, and the sample seed command runs successfully.
