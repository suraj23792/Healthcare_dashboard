## 🏥 Healthcare Portal 
A comprehensive web-based Healthcare Portal built using the Django framework. This platform is designed to streamline hospital operations, allowing seamless management of patients, doctors, appointments, and pharmacy inventory.

## 🚀 Features
User Authentication & Management: Separate modules for managing secure accounts for patients and medical staff.

Appointment Scheduling: Patients can book, view, and manage their doctor appointments efficiently.

Doctor Directory: Profiles and information regarding specialized doctors available on the platform.

Pharmacy Management: Tracks medicine inventory, prescriptions, and stock details.

Deployment Ready: Configured with Procfile and build.sh for smooth deployment on cloud platforms like Render.

## Sceenshots
First Page
<img width="1885" height="932" alt="Screenshot 2026-07-28 183316" src="https://github.com/user-attachments/assets/f88a1594-6d0d-4cf7-98d2-6762f91c92a7" />
Registration Page
<img width="1877" height="896" alt="Screenshot 2026-07-28 183336" src="https://github.com/user-attachments/assets/a9360e12-35f4-49ac-9997-e8b6e9faefdf" />
Dashboard
<img width="1897" height="951" alt="Screenshot 2026-07-28 183841" src="https://github.com/user-attachments/assets/da043dda-0341-4559-8914-bdfc44db3991" />





## 🛠️ Tech Stack
Backend: Python, Django

Database: SQLite (Development)

Frontend: HTML, CSS, JavaScript (Django Templates)

Deployment Tools: Gunicorn, Whitenoise

## 📁 Project Structure
Plaintext
healthcare_dashboard/
│
├── accounts/          # User authentication and profile management
├── appointments/      # Patient-doctor appointment booking logic
├── doctors/           # Doctor profile and specialty management
├── healthcare_dashboard/ # Main project configuration settings
├── patients/          # Patient records and dashboard
├── pharmacy/          # Pharmacy inventory and medicine management
├── static/css/        # Stylesheets and static assets
├── templates/         # HTML templates
├── Procfile           # Process file for deployment
├── build.sh           # Build script
├── manage.py          # Django project management utility
└── requirements.txt   # Project dependencies
⚙️ Installation & Setup
Clone the repository:

Bash
git clone https://github.com/suraj23792/healthcare_dashboard.git
cd healthcare_dashboard
Create and activate a virtual environment:

Bash
python -m venv venv
source venv/bin/activate   # On Windows use: venv\Scripts\activate
Install dependencies:

Bash
pip install -r requirements.txt
Apply database migrations:

Bash
python manage.py makemigrations
python manage.py migrate
Run the development server:

Bash
python manage.py runserver
Open your browser and navigate to [http://127.0.0.1:8000/](http://127.0.0.1:8000/) to view the application.

👨‍💻 Author
Suraj

GitHub: @suraj23792
