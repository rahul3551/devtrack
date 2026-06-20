# DevTrack

Simple Django-based issue tracker used for demonstration and exercises.

**Overview:**
- Minimal project that stores reporters and issues in JSON files (`reporters.json`, `issues.json`).
- Provides two main API endpoints: `/reporters/` and `/issues/`.

**Requirements:**
- Python 3.8+ (tested on 3.9/3.10)
- Virtual environment tool (venv)
- (Optional) `requirements.txt` with dependencies; otherwise install `Django`.


**API Endpoints**

- `GET /reporters/` — returns list of reporters
- `GET /reporters/?id=<id>` — returns reporter with given id (404 if not found)
- `POST /reporters/` — create reporter (JSON body: `id`, `name`, `email`, `team`)

- `GET /issues/` — returns list of issues
- `GET /issues/?id=<id>` — returns issue by id (404 if not found)
- `GET /issues/?status=<status>` — filter issues by `status`
- `POST /issues/` — create issue (JSON body: `id`, `title`, `description`, `status`, `priority`, `reporter_id`)

See the view implementations in `app/views.py` for validation and behaviour.


**Postman tests / Screenshots**

The Postman test screenshots are included in the `screenshots/` folder. Below are embedded previews (will render on GitHub when images are present):

![Postman 128](screenshots/Screenshot%20%28128%29.png)
![Postman 127](screenshots/Screenshot%20%28127%29.png)
![Postman 126](screenshots/Screenshot%20%28126%29.png)
![Postman 125](screenshots/Screenshot%20%28125%29.png)
![Postman 124](screenshots/Screenshot%20%28124%29.png)
![Postman 123](screenshots/Screenshot%20%28123%29.png)
