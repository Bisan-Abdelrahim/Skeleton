# FinalProject — Django Project Skeleton

## Overview

A Django REST Framework project skeleton designed to follow best practices for project structure, dependency management, security, and maintainability.

The goal is to establish a clean and reusable foundation before implementing business requirements.

## 1. Project Initialization

- Used Python 3.12.
- Used UV for Python version, virtual environment, and dependency management.
- Used `pyproject.toml` to define project dependencies.
- Used `uv.lock` to ensure reproducible installations.
- Used `.python-version` to maintain a consistent Python version.
- Used `.venv` to isolate project dependencies.

## 2. Dependency Management

Dependencies are separated into two groups:

### Core Dependencies

- **Django:** Backend framework.
- **Django REST Framework:** REST API development.
- **Django Environ:** Environment variable management.

### Development Dependencies

- **Pytest:** Automated testing.
- **Pytest-Django:** Django testing integration.
- **Ruff:** Code linting and formatting.

This separation keeps production dependencies minimal and development tools organized.

## 3. Project Structure

The Django project was initialized using a dedicated `config` package to separate project configuration from future business applications.

```text
FinalProject/
├── config/
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   │   └── test.py
│   ├── __init__.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── .env
├── .env.example
├── .gitignore
├── .python-version
├── .venv/
├── manage.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## 4. Environment Variables

Configuration values are separated from the source code using Django Environ.

- `.env`: Stores actual environment-specific values and secrets.
- `.env.example`: Provides a configuration template for other developers.
- `.gitignore`: Excludes sensitive files, virtual environments, and generated files from version control.

Configured environment variables:

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`

This follows the Twelve-Factor App principle of separating configuration from code.

## 5. Settings Configuration

Settings are divided into four modules to avoid duplication and support different environments.

| File | Responsibility |
|---|---|
| `base.py` | Shared project settings. |
| `development.py` | Local development configuration. |
| `production.py` | Production and security configuration. |
| `test.py` | Isolated testing configuration. |

Each environment imports the shared settings from `base.py` and overrides specific values when necessary.

`DJANGO_SETTINGS_MODULE` determines which settings module Django uses.

## 6. Database Configuration

- Selected PostgreSQL for development and production consistency.
- Installed `psycopg` as the database driver using UV.
- Created a dedicated database and application user.
- Stored database credentials in environment variables.
- Centralized database configuration in `base.py`.
- Verified the database connection before applying migrations.

Initial migrations are deferred until the custom user model is configured.

## 7. Application Structure and Custom User Model

- Organized applications under the `apps/` package.
- Created a custom user model using `AbstractUser`.
- Registered the custom user model in Django Admin.
- Prepared services, selectors, serializers, helpers, and tests.
- Configured versioned API routing.
- Applied initial PostgreSQL migrations.

This structure improves modularity, separation of concerns, and future extensibility.


## 8. Common and Infrastructure

- Created `common/` for shared, reusable components and utilities.
- Created `infrastructure/` for future external service integrations.
- Separated shared functionality and external integrations from domain-specific business logic.

Additional modules will be introduced only when required to avoid overengineering.

## 9. DRF Configuration

- Centralized REST Framework settings in `base.py`.
- Configured session-based authentication.
- Required authentication by default.
- Created a reusable pagination class in `common/`.

This ensures consistent API behavior and secure defaults.

## 10. Code Quality and Testing

- Configured Ruff for linting and formatting.
- Configured Pytest in `pyproject.toml`.
- Prepared an isolated PostgreSQL test database.
- Organized application-level and project-level tests.
- Added initial user model and settings tests.

This ensures consistent code quality and prepares the project for automated testing.


## External Media Storage

- Added `django-storages` with S3 support.
- Prepared configurable external media storage using environment variables.
- Separated file storage from application logic.
- Configured in-memory storage for automated tests.

External storage activation requires valid provider credentials and connection verification.
Remaining Steps — Amazon S3 Integration
- Create an AWS account and an S3 bucket.
- Configure IAM permissions for secure bucket access.
- Obtain the required AWS credentials.
- Populate the environment variables in .env.
- Enable external storage by setting USE_S3=True.
- Test file upload, retrieval, and deletion.
- Verify file access permissions and security.
Current Status: The project is configured to support Amazon S3, but the actual connection and integration testing are still pending.


## Docker Integration

Docker was added to provide a consistent and isolated environment for running the project.

### Architecture
- **Django:** Runs in a custom image built using the project Dockerfile.
- **PostgreSQL:** Runs in a separate container using the official PostgreSQL image.
- **Docker Compose:** Manages both services and their communication.
- **Volumes:** Persist database data independently of containers.
- **Dockerignore:** Excludes unnecessary and sensitive files from the build context.


 Access Django Admin at `http://localhost:8000/admin/`.

To stop the containers:

`docker compose down`