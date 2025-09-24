# Hostel Management System

A full-stack, role-based web application designed to streamline daily operations and communication within a student hostel. This project is built with Django and HTMX to provide a fast, modern, and interactive user experience without the overhead of a large JavaScript framework.

## ✨ Features

* **Role-Based Dashboards:** Separate, permission-gated dashboards for Admins (staff) and Students.
    * **Admin Dashboard:** A comprehensive overview of all hostel activities, including live stats for parcels, laundry, equipment, and service requests.
    * **Student Dashboard:** A personalized view showing only the information relevant to the logged-in student.
* **Parcel Management:** Admins can log incoming parcels, and the system automatically notifies students via SMS. Students can view their pending parcels.
* **Live Washing Machine Status:** A pictorial, real-time view of all washing machines, showing their status (Available, In Use, Maintenance).
* **Sports Equipment Loaning:** A system for tracking borrowed equipment, including loan details and due dates.
* **Room Service Ticketing:** Students can submit requests for room cleaning or other issues, which admins can then track and resolve.
* **Automated SMS Notifications:** Integrated with the Twilio API to send real-time SMS alerts to students when their parcels arrive.

## 🛠️ Tech Stack

* **Backend:** Python, Django, PostgreSQL (Production), SQLite (Development)
* **Frontend:** HTML, CSS, JavaScript, HTMX, Tailwind CSS
* **External APIs:** Twilio REST API for SMS
* **Development:** Node.js/npm (for Tailwind build), Python Virtual Environments (`venv`)
* **Deployment (Planned):** Gunicorn, WhiteNoise, Render/Railway

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

* Python (3.8+)
* Node.js and npm
* PostgreSQL

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YourUsername/your-repo-name.git](https://github.com/YourUsername/your-repo-name.git)
    cd your-repo-name
    ```

2.  **Create and activate a Python virtual environment:**
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Python dependencies:**
    *(First, you need to create the `requirements.txt` file if it doesn't exist)*
    ```bash
    # Run this once to generate the file:
    pip freeze > requirements.txt

    # Then, run this to install:
    pip install -r requirements.txt
    ```

4.  **Install JavaScript dependencies:**
    ```bash
    npm install
    ```

5.  **Set up your environment variables:**
    * Create a file named `.env` in the project root.
    * Copy the contents of `.env.example` (or create it with the following content) and fill in your details.
    ```env
    # Django
    SECRET_KEY='your-django-secret-key-here'
    DEBUG=True

    # PostgreSQL Database
    DB_NAME=hostel_db
    DB_USER=postgres
    DB_PASSWORD=your_db_password

    # Twilio API
    TWILIO_ACCOUNT_SID=your_twilio_sid
    TWILIO_AUTH_TOKEN=your_twilio_auth_token
    TWILIO_PHONE_NUMBER=your_twilio_phone_number
    ```

6.  **Set up the database:**
    * Make sure your PostgreSQL server is running.
    * Create a new database with the name you specified in your `.env` file (e.g., `hostel_db`).
    * Apply the migrations:
        ```bash
        python manage.py migrate
        ```

7.  **Create a superuser:**
    ```bash
    python manage.py createsuperuser
    ```

### Running the Application

You need to run two processes in two separate terminals.

* **Terminal 1: Start the Tailwind CSS build process:**
    ```bash
    npm run tailwind:watch
    ```
    *(**Note:** You may need to add this script to your `package.json` file under `"scripts"`: `"tailwind:watch": "npx tailwindcss -i ./static/src/input.css -o ./static/css/output.css --watch"`)*

* **Terminal 2: Start the Django development server:**
    ```bash
    python manage.py runserver
    ```

Your application will be available at `http://127.0.0.1:8000/`.

---
## 📄 License

This project is licensed under the MIT License - see the `LICENSE` file for details.
