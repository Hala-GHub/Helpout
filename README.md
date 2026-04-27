## HELPOUT – Community Support Platform

HELPOUT is a web-based application designed to support newcomers by providing access to essential services, community information, and secure user authentication. The project integrates static informational pages with a Django-based authentication system to deliver a structured and user-friendly experience.

# Project Overview

This application demonstrates the integration of a multi-page website with a complete authentication system. Users can browse informational content and create accounts to access additional features such as a personal dashboard.

# Features
Multi-page website including Home, About, Services, and Contact
User registration and login system
Secure authentication using Django built-in functionality
Dynamic navigation bar based on user authentication status
Dashboard access for authenticated users
Responsive interface using Tailwind CSS and DaisyUI

# Technologies Used
Django 6
Python
HTML
Tailwind CSS
DaisyUI
SQLite

# Pages Overview

Home
Provides an overview of the platform and highlights available services.

About
Explains the mission and purpose of the HELPOUT platform.

Services
Displays the support services available for users, including learning and career support.

Contact
Provides contact information for users seeking assistance.

Login
Allows existing users to securely access their accounts.

Register
Allows new users to create an account.

# Screenshots

Home Page
About Page
Services Page
Contact Page
Login Page
Register Page


# Installation and Setup

Clone the repository:

git clone https://github.com/your-username/your-repo-name.git

cd your-repo-name

Create a virtual environment:

python -m venv venv

Activate the environment:

Windows
venv\Scripts\activate

Mac or Linux
source venv/bin/activate

Install dependencies:

pip install django

Apply migrations:

python manage.py migrate

Run the development server:

python manage.py runserver

Open the application in your browser:

http://127.0.0.1:8000/

## Authentication

Users can register and log in through the application. After successful login, users are redirected to a dashboard. The navigation bar updates dynamically depending on whether the user is authenticated.

# Project Structure

static_pages_ex2
accounts
static_pages_templates
templates
static
Screenshot
db.sqlite3
manage.py

## Learning Outcomes

This project demonstrates practical experience in:

Integrating multiple Django apps
Implementing authentication systems
Using template inheritance
Structuring a scalable Django project
Designing user interfaces with modern CSS frameworks

# Author
## Hala Korayem

# Future Improvements
Add user profile functionality
Connect contact form to backend email handling
Store services dynamically in the database
Improve accessibility and usability