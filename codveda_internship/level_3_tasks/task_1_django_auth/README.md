# Task 1: Django Authentication System

This project is part of the Codveda Technology Python Development Internship portfolio.

## 1. Project Overview
The **Django Authentication System** is a responsive web application built with Django 5.x and Bootstrap 5. It features user registration, secure login/logout, password reset links, email activation token generation, dynamic profile configurations (with user bios and role selections), and a customized Django Admin view.

## 2. Problem Statement
Securing access to web resources requires robust user management, including secure password storage, protection against CSRF/Session hijacking, role-based controls, and verified email flows. Implementing this securely from scratch is error-prone. This project leverages Django's built-in cryptographic security layer to construct a production-ready authentication wrapper with custom user roles and verification statuses.

## 3. Objectives
- Install and configure Django apps, database schemas, and static routes.
- Implement user profiles synced via Django Database Signals.
- Configure secure session controls, registration logic, and password reset procedures.
- Style templates using Bootstrap 5, complete with CSRF and error validation mappings.

## 4. Features
- **User Registration**: Custom form validating unique email registrations.
- **Role Management**: System support for Admin, Editor, and Viewer roles.
- **Profile Generation**: Automated creation of User Profiles via `post_save` signals.
- **Console Email Verification**: Renders activation tokens directly to the development console to avoid needing external SMTP.
- **Admin Dashboard Integration**: Integrates profile and role information into standard User list pages.

## 5. Technologies Used
- **Language**: Python 3.12+
- **Framework**: Django 5.x
- **Libraries**: `django-crispy-forms`, `crispy-bootstrap5`
- **Database**: SQLite3
- **CSS Framework**: Bootstrap 5

## 6. Folder Structure
```text
task_1_django_auth/
├── manage.py
├── requirements.txt
├── README.md
├── django_auth_system/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── accounts/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── signals.py
│   ├── admin.py
│   └── tests.py
├── templates/
│   ├── base.html
│   ├── home.html
│   └── accounts/
│       ├── login.html
│       ├── register.html
│       ├── profile.html
│       ├── password_reset.html
│       ├── password_reset_done.html
│       ├── password_reset_confirm.html
│       ├── password_reset_complete.html
│       └── email_verification_failed.html
└── static/
    └── css/
        └── styles.css
```

## 7. Complete Source Code
Source code is distributed throughout the subdirectories under `level_3_tasks/task_1_django_auth/`. Key files:
- [settings.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_3_tasks/task_1_django_auth/django_auth_system/settings.py)
- [models.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_3_tasks/task_1_django_auth/accounts/models.py)
- [views.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_3_tasks/task_1_django_auth/accounts/views.py)
- [forms.py](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_3_tasks/task_1_django_auth/accounts/forms.py)

## 8. Line-by-line Explanation
- **`accounts/models.py` (`Profile`)**: Adds `role` (Admin/Editor/Viewer) and `email_verified` fields, linking to the standard User model via a `OneToOneField`.
- **`accounts/signals.py`**: Connects a `post_save` listener to the `User` model. When a user is created, a `Profile` instance is automatically generated.
- **`accounts/forms.py` (`UserRegisterForm`)**: Extends `UserCreationForm` to collect `email`, `first_name`, `last_name`, and `role` options. Uses `clean_email()` to enforce email uniqueness.
- **`accounts/views.py`**:
  - **`register`**: Saves the user model, generates a verification token, constructs a validation link, and outputs it to the server console.
  - **`verify_email`**: Decodes the base64 user ID and token, and marks the user's email as verified.

## 9. Error Handling
- **Form Validation**: Captures weak passwords or duplicate emails, displaying errors in the UI.
- **Expired Tokens**: Displays a warning if a user clicks an expired email verification link.
- **Permission Access Control**: Protects views using `@login_required`.

## 10. Testing Guide
To run unit tests:
```bash
python manage.py test accounts
```

## 11. Sample Output
```text
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
....
----------------------------------------------------------------------
Ran 4 tests in 2.178s

OK
Destroying test database for alias 'default'...
```

## 12. Requirements.txt
Included in [requirements.txt](file:///C:/Users/SANIYA/.gemini/antigravity/scratch/codveda_internship/level_3_tasks/task_1_django_auth/requirements.txt).

## 13. GitHub Repository Structure
```text
codveda_internship/
├── level_3_tasks/
│   └── task_1_django_auth/
│       ├── manage.py
│       ├── requirements.txt
│       ├── django_auth_system/
│       ├── accounts/
│       ├── templates/
│       ├── static/
│       └── README.md
```

## 14. Resume Project Description
**Django Role-Based Authentication System (Codveda Internship)**: Developed a secure role-based auth portal in Django. Synced profiles using database signal receptors, customized standard user fields, and integrated Django's default hashing and CSRF protections. Added support for token email verification and custom Django admin configurations.

## 15. LinkedIn Project Description
🔐 Project 7 complete! Built a secure Django Authentication System. Utilized database signals for profile generation, implemented roles permissions, and added custom forms verification styled with Bootstrap 5. #Django #WebSecurity #Bootstrap #PythonWebDevelopment

## 16. Viva Interview Questions with Answers
- **Q**: What are Django signals, and how are they used in this app?
  - **A**: Django signals allow decoupled applications to get notified of actions elsewhere in the project. We use `post_save` signals to automatically create a `Profile` instance whenever a new `User` is registered.
- **Q**: How does Django protect against Cross-Site Request Forgery (CSRF)?
  - **A**: By embedding a unique secret token inside forms using the `{% csrf_token %}` tag. The server validates this token on POST requests to ensure they originated from the authenticated user.

## 17. Common Mistakes
- Hardcoding the sender email settings in settings.py without using environment configuration.
- Forgetting to import the signals module in `apps.py`'s `ready()` method, preventing signals from firing.

## 18. Possible Enhancements
- Integration of Multi-Factor Authentication (MFA) via TOTP.
- Profile picture uploads using AWS S3 storage.
