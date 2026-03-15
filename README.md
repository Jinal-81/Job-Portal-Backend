# Job Portal Backend API

A scalable backend API for a Job Portal using Django REST Framework. The project features role-based access control, job postings, job search with Elasticsearch, application tracking with resume uploads, and asynchronous email notifications with Celery.

## Prerequisites

- Docker and Docker Compose

## Technology Stack

- **Backend**: Django, Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: JWT (JSON Web Tokens)
- **Search Engine**: Elasticsearch
- **Caching & Message Broker**: Redis
- **Task Queue**: Celery
- **Containerization**: Docker, Docker Compose

## Setup and Installation

1. **Clone the repository** (if applicable) and navigate to the project directory:
   ```bash
   cd job_portal
   ```

2. **Build and start the Docker containers**:
   ```bash
   docker-compose up --build
   ```
   This will start:
   - PostgreSQL (port 5432)
   - Redis (port 6379)
   - Elasticsearch (ports 9200, 9300)
   - Django Web Server (port 8000)
   - Celery Worker

3. **Run database migrations**:
   In a separate terminal, run:
   ```bash
   docker-compose exec web python manage.py makemigrations users jobs applications
   docker-compose exec web python manage.py migrate
   ```

4. **Create Elasticsearch Index**:
   ```bash
   docker-compose exec web python manage.py search_index --rebuild
   ```

5. **Create a superuser** (optional, for admin access):
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

## API Documentation

Swagger UI is available at `http://localhost:8000/swagger/`. This provides detailed, interactive documentation for the following API endpoints.

### Users (Authentication & Profiles)

- `POST /api/users/register/` - Register as a new User (Candidate or Recruiter). Requires `role` ("CANDIDATE" or "RECRUITER").
- `POST /api/users/login/` - Obtain JWT access and refresh tokens.
- `POST /api/users/token/refresh/` - Refresh JWT token.
- `GET/PUT /api/users/profile/` - View/update user details.
- `GET/PUT /api/users/profile/recruiter/` - View/update Recruiter specific profile details.
- `GET/PUT /api/users/profile/candidate/` - View/update Candidate specific profile details.

### Jobs

- `GET /api/jobs/jobs/` - List all jobs (Authenticated).
- `POST /api/jobs/jobs/` - Create a job (Recruiter only).
- `GET/PUT/DELETE /api/jobs/jobs/{id}/` - Retrieve, update, delete a job (Recruiter only).
- `GET /api/jobs/search/?q=backend&location=remote` - Search jobs via Elasticsearch (Title, Description, Location, Salary).
- `GET /api/jobs/saved-jobs/` - List saved jobs (Candidate only).
- `POST /api/jobs/saved-jobs/` - Save a job (Candidate only). Requires `job` ID.
- `DELETE /api/jobs/saved-jobs/{id}/` - Unsave a job.

### Applications

- `GET /api/applications/` - List applications (Candidates see their own, Recruiters see applications for their posted jobs).
- `POST /api/applications/` - Apply to a job (Candidate only). Expects `job` ID, `resume` (file), and `cover_letter`. Triggers Celery task to send emails.
- `PUT /api/applications/{id}/` - Update an application status (Recruiter only).

## Notes

- **Email Deliverability**: Currently configured to output emails to the console (`django.core.mail.backends.console.EmailBackend`). In a production setting, configure an SMTP backend (e.g., SendGrid, AWS SES) in `settings.py`.
- **JWT Tokens**: Include the generated access token from `/api/users/login/` in the `Authorization` header of subsequent requests: `Authorization: Bearer <your_token>`.
