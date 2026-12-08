# CodeQuest

CodeQuest is a Django coding practice platform for students. The current vertical slice is the coding challenge workflow: an admin manages challenges, a logged-in student browses challenges, submits an answer, receives an immediate result, and reviews only their own submissions.

## Live demo

The public CodeQuest deployment runs on Render. [Open CodeQuest](https://codequest-mantuhac-jaylord-g2.onrender.com)

| Role | Username | Test password |
| --- | --- | --- |
| Admin | `codequest_demo_admin` | `CQ-admin-9M7rX5nV3c` |
| Student | `codequest_demo_student` | `CQ-student-6Wk2qJ8pF4` |

Use the Admin account to manage challenges. To try the student workflow, open **Demo: Add two numbers**, submit `12`, and check for **Correct** in **My Submissions**.

## Render deployment

1. In Supabase, copy the **Session pooler** PostgreSQL URI on port `5432`. Fill in the database password and percent-encode any reserved URL characters in it.
2. Create a Render **Web Service** from this GitHub repository. Select **Python 3**, the `main` branch, the **Singapore** region, and the **Free** instance type. Leave **Root Directory** blank.
3. Enter these commands.

   | Render field | Value |
   | --- | --- |
   | Build Command | `bash scripts/render-build.sh` |
   | Start Command | `bash scripts/render-start.sh` |

4. Set these environment variables in the Render dashboard.

   | Variable | Value |
   | --- | --- |
   | `DATABASE_URL` | The Supabase Session pooler URI |
   | `SECRET_KEY` | A generated Django secret key |
   | `DEBUG` | `False` |
   | `DEMO_ADMIN_PASSWORD` | The Admin test password listed above |
   | `DEMO_STUDENT_PASSWORD` | The Student test password listed above |

5. Click **Deploy Web Service**. The build script installs dependencies and runs `collectstatic` for WhiteNoise. The start script applies migrations to Supabase, seeds the test accounts and sample challenges, and starts Gunicorn. Django uses `RENDER_EXTERNAL_HOSTNAME` to configure `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`.
6. Once Render shows **Live**, open the deployment in a private window. Test both demo logins, submit a challenge answer as the Student, and check the custom 404 page at `/does-not-exist/`.

## Local setup

1. Create and activate a virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and set a local `SECRET_KEY`. The example enables SQLite. To use Supabase locally, set `USE_SQLITE_DEV=False` and set `DATABASE_URL` to the pooler URI.
4. Run `python manage.py migrate`.
5. Create an administrator with `python manage.py createsuperuser`. Public registration creates student accounts only.
6. Load the starter collection with `python manage.py seed_challenges`.
7. Start the server with `python manage.py runserver`.

## Core Feature Flow

- Admins create, edit, view, and delete coding challenges.
- Students browse challenge details and submit answers.
- Submissions are stored with student and challenge foreign keys.
- Answers are checked against the challenge's expected output.
- Students can view their own submission history; other users' submissions are not exposed.

## Account Feature

- Registration validates required fields, email format, uniqueness, and matching passwords.
- Django authentication hashes passwords and protects authenticated pages.
- Student and Admin users are routed to role-specific dashboards.
- Users can view and update only their own profile details.

## Testing

Run the full test suite with `python manage.py test`. For an offline environment, set `USE_SQLITE_DEV=True` in `.env` before running tests; the test database is created and removed by Django. The suite covers registration and role protection, challenge validation and submission, record privacy, HTTP methods, and custom error pages.
