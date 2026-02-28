# ISOW App Prototype

Membership and course registration platform for the International Student Organisation Wageningen (ISOW).

## Overview

A Django web application that handles member registration with tiered membership plans, mock payment processing, and course enrollment with capacity management. Features role-based access control (Student, Teacher, Admin) with dedicated dashboards for each role.

## Tech Stack

- **Backend:** Django 5.1, Python
- **Frontend:** Django Templates, Tailwind CSS 4
- **Database:** SQLite
- **Image Processing:** Pillow

## Features

- **User Authentication** — Registration, login/logout, role-based access with custom `@role_required` decorator
- **Membership Management** — 12-month (€20) and 6-month (€12.50) plans with start/end date tracking
- **Mock Payment Flow** — Simulated iDEAL payment with Dutch bank selection (ING, Rabobank, ABN AMRO, etc.)
- **Course Management** — Create courses with quarterly scheduling (Q1–Q4), set capacity limits, auto-generate session dates
- **Enrollment System** — One-click enroll/unenroll, capacity tracking, duplicate prevention
- **Admin Panel** — Member management table, role assignment, payment status overview
- **Digital ID Card** — Profile view with role-colored badge and membership details

## Project Structure

```
isow_app_prototype/
├── isow/                  # Django project settings & URL config
├── accounts/              # User auth, membership, payment, admin views
│   ├── models.py          # Member (custom user), Membership
│   ├── views.py           # Auth, profile, payment, admin panel
│   ├── decorators.py      # @role_required access control
│   └── management/        # seed_admin command
├── courses/               # Course CRUD, enrollment, roster
│   └── models.py          # Course, Enrollment, CourseSession
├── templates/             # Tailwind-styled HTML templates
└── requirements.txt
```

## Getting Started

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_admin   # Creates admin/admin account
python manage.py runserver
```

## Context

Built as a demo prototype for ISOW, a student organization at Wageningen University. Demonstrates full-stack web development with Django including user authentication workflows, payment integration patterns, and course scheduling logic.
