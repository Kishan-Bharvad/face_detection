# Face Detection Attendance System

This project is a Django-based employee attendance system that uses webcam face recognition to mark attendance in a MySQL database.

The web app provides a simple start page. When the user clicks **Start**, Django calls the face-recognition routine in `Main.py`, opens the webcam, compares detected faces against saved face encodings, and records each recognized employee as `in` or `out`.

## What This Project Is For

The project is intended to automate employee attendance by replacing manual check-in/check-out with face recognition.

It can:

- Open a webcam and detect faces using OpenCV and `face_recognition`.
- Compare detected faces with known encodings stored in `newEncodeFile12.p`.
- Extract the employee id and name from the matched encoding label.
- Insert attendance records into a MySQL table.
- Alternate each recognized employee between `in` and `out`.
- Prevent repeated entries for the same employee within 180 seconds.
- Speak a greeting or goodbye using text-to-speech.
- Provide Django admin access for employee and attendance models.

## How It Works

1. The home page at `/` renders `templates/index.html`.
2. The **Start** button submits a POST request to `/submitquery`.
3. `myapp.views.submitquery()` imports and runs `newFD()` from `Main.py`.
4. `newFD()` opens the default webcam with OpenCV.
5. Each frame is scanned for faces.
6. Detected faces are compared with encodings loaded from `newEncodeFile12.p`.
7. When a face matches with distance `<= 0.4`, the employee id is taken from the saved label.
8. `query.py` inserts a row into the MySQL `attendance_table`.
9. Press `h` in the OpenCV window to stop the camera loop.

## Project Structure

```text
face_detection/
|-- Main.py                  # Webcam face recognition and attendance logic
|-- query.py                 # Direct MySQL insert helper
|-- manage.py                # Django management script
|-- requirements.txt         # Python dependencies
|-- newEncodeFile12.p        # Pickled known face encodings
|-- myapp/
|   |-- admin.py             # Registers models in Django admin
|   |-- models.py            # Employee and attendance models
|   |-- urls.py              # App routes
|   `-- views.py             # Home page and Start button handler
|-- mypro/
|   |-- settings.py          # Django settings
|   |-- urls.py              # Project routes
|   |-- asgi.py
|   `-- wsgi.py
|-- templates/
|   `-- index.html           # Main web page
`-- static/
    `-- 3.jpg                # Background image used by the page
```

## Main Components

### `Main.py`

Contains the face-recognition loop.

Important functions:

- `newFD()`: starts the webcam, recognizes faces, and logs attendance.
- `gritting(name)`: speaks a greeting based on the current hour.

Important behavior:

- Uses webcam index `0`.
- Uses a face-match threshold of `0.4`.
- Uses a 180-second cooldown per employee.
- Alternates attendance type between `in` and `out`.
- Exits when the user presses `h`.

### `query.py`

Contains `queryclass.insert_emp_attandace()`, which connects to MySQL and inserts an attendance row.

Current database connection:

```python
host = 'localhost'
port = '3306'
user = 'root'
password = '<set DB_PASSWORD in .env>'
database = 'employee1'
```

### Django App

The Django app defines two database models:

- `employee`
- `attendance_table`

The admin site is available at:

```text
/admin/
```

## Database Tables

The Django models map to these MySQL tables:

### `employee`

| Field | Type | Purpose |
| --- | --- | --- |
| `id` | BigAutoField | Primary key and employee id |
| `name` | CharField | Employee name |
| `address` | CharField | Employee address |
| `contect` | CharField | Contact number |
| `email` | EmailField | Employee email |

### `attendance_table`

| Field | Type | Purpose |
| --- | --- | --- |
| `id` | BigAutoField | Primary key |
| `emp_id` | ForeignKey | Linked employee |
| `Date` | DateField | Attendance date |
| `Time` | TimeField | Attendance time |
| `Type` | CharField | `in` or `out` |

## Requirements

- Python 3.8+
- MySQL server
- A working webcam
- CMake/build tools required by `dlib` and `face_recognition`

Install Python packages:

```bash
pip install -r requirements.txt
```

`Main.py` also imports `pyttsx3`, but it is not currently listed in `requirements.txt`. Install it if voice greetings are needed:

```bash
pip install pyttsx3
```

## Setup

1. Create and activate a virtual environment.

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install dependencies.

   ```bash
   pip install -r requirements.txt
   pip install pyttsx3
   ```

3. Create a MySQL database named `employee1`.

4. Update database credentials in both files if your local MySQL setup is different:

   - `mypro/settings.py`
   - `query.py`

5. Run migrations.

   ```bash
   python manage.py migrate
   ```

6. Create an admin user if you want to manage employees from Django admin.

   ```bash
   python manage.py createsuperuser
   ```

7. Add employee records to the database.

8. Make sure `newEncodeFile12.p` contains face encodings whose labels follow this pattern:

   ```text
   employeeId_employeeName
   ```

   Example:

   ```text
   1_Kishan
   ```

9. Start the Django development server.

   ```bash
   python manage.py runserver
   ```

10. Open the app.

   ```text
   http://127.0.0.1:8000/
   ```

## Usage

1. Open the home page.
2. Click **Start**.
3. Allow the webcam window to open.
4. Face the camera.
5. If the face matches a known encoding, attendance is inserted into MySQL.
6. Press `h` in the OpenCV window to stop the face-recognition loop.

## Current Limitations

- Database credentials are hardcoded in source files.
- `DEBUG` is set to `False`, and `ALLOWED_HOSTS` only contains the Azure hostname. For local development, add `127.0.0.1` or `localhost` to `ALLOWED_HOSTS`.
- `Main.py` currently loads encodings from `keku42/face_detection/newEncodeFile12.p`, while the file in this repository is named `newEncodeFile12.p` at the project root. That path may need to be updated before running locally.
- Face encoding generation code is not included in this repository.
- The web request blocks while the OpenCV camera loop is running.
- SQL inserts are built with string formatting instead of parameterized queries.
- The model methods are named `_str_` instead of `__str__`, so Django admin display names may not work as intended.
- The field name `contect` appears to be a typo for `contact`.

## Suggested Improvements

- Move secrets and database credentials to environment variables.
- Add a face-encoding generation script.
- Use Django ORM or parameterized SQL for attendance inserts.
- Run face recognition outside the request-response cycle, for example as a background process.
- Add an attendance dashboard.
- Add authentication and role-based access.
- Add tests for database insertion and attendance state behavior.

## Deployment Notes

The settings file includes WhiteNoise static-file configuration and an Azure hostname:

```python
ALLOWED_HOSTS = ["facedetect9724.azurewebsites.net"]
```

For production deployment, review:

- `SECRET_KEY`
- `DEBUG`
- `ALLOWED_HOSTS`
- MySQL credentials
- static-file collection
- webcam availability on the target machine
