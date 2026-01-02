# Student Attendance Management System

A web-based attendance tracking system with facial recognition and ID scanning, built with Flask and modern glassmorphism UI.

## Features

- **Student Management** - Add, edit, delete students with webcam photo capture
- **Attendance Tracking** - Quick ID scanning with automatic timestamp recording
- **Admin Portal** - Secure login, view attendance records, manage students
- **Real-time Validation** - Photo-first registration workflow with live preview
- **Search & Filter** - Quick search across student and attendance records
- **Toast Notifications** - Real-time feedback for all actions
- **Responsive Design** - Works on desktop, tablet, and mobile devices

## Tech Stack

- **Backend**: Flask, Python 3.x, SQLite
- **Frontend**: Tailwind CSS, JavaScript, Webcam.js, Notyf
- **Styling**: Glassmorphism with teal/emerald gradient theme

## Installation

1. **Setup environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install flask
   ```

2. **Run application**
   ```bash
   python app.py
   ```

3. **Access**: Open `http://127.0.0.1:5000` in your browser

## Usage

**Students**: Tap ID card or enter ID number on home page to log attendance

**Admins**:
- Login via "Admin Portal"
- Manage students (add/edit/delete)
- View attendance records
- Search and filter data

## Authors

Justine Paraiso & Real Jhon Palacio
3rd Year IT | IT-ELPYTH Final Project

---

© 2024 | Powered by Flask & Tailwind CSS
