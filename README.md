# Moodify - Mood-Based Music & Quote App (Flask + XAMPP MySQL)

## What this package contains
- Full Flask app (backend) with templates, Tailwind-based frontend (via CDN).
- MySQL schema SQL (db_init.sql) with sample data.
- Admin panel (login) + CRUD for moods/songs/quotes.
- Rule-based mood detection with **optional** ML/Transformer integration (instructions).
- Dockerfile and docker-compose example for containerized run (MySQL + Flask).
- Unit tests (pytest) and GitHub Actions workflow.
- `.github/workflows/ci.yml` to run tests and lint.

## No command-line? No problem.
You can **create a GitHub repo through the GitHub website** and upload the ZIP from this package using your browser — no CMD/PowerShell required. Steps below under "Upload to GitHub (web UI)".

## Quick local run (if you decide to use terminal later)
1. Start XAMPP -> MySQL
2. Import `db_init.sql` into phpMyAdmin
3. Create virtualenv and install requirements:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python app.py
   ```
5. Visit http://127.0.0.1:5000

## Docker (optional)
There's a `docker-compose.yml` and `Dockerfile` included. Use Docker Desktop and the Docker Compose UI to run containers without CLI.

## Upload to GitHub (web UI) — no terminal needed
1. Go to https://github.com and sign in.
2. Click **"New repository"**.
3. Fill repo name (e.g., moodify) and create repository.
4. On the repository page click **"Add file" → "Upload files"**.
5. Drag & drop the contents of this ZIP (or upload the ZIP and then unzip locally to upload files) into the upload area.
6. Commit the upload (scroll down and click "Commit changes").
7. To activate GitHub Actions, open `.github/workflows/ci.yml` on the repo web UI — GitHub will automatically detect workflows and run them on pushes.

## Admin login
- default admin username: `admin`
- default admin password: `admin123` (will be hashed on first login)

## Optional ML integration
- The app uses a deterministic rule-based detector by default (works without internet).
- To use a transformer-based detector, follow instructions in `ml/README.md` — it requires internet on first run to download models.

----
