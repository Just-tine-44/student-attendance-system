# Student Attendance Management System

A web-based attendance tracking system with webcam photo capture and RFID scanning, built with Flask and modern glassmorphism UI.

## Features

- **Student Management** - Add, edit, delete students with webcam photo capture
- **Attendance Tracking** - Quick RFID card scanning with automatic timestamp recording
- **Admin Portal** - Secure login, view attendance records, manage students
- **Real-time Validation** - Photo-first registration workflow with live camera preview
- **Search & Filter** - Quick search across student and attendance records
- **Toast Notifications** - Real-time feedback with Notyf for all actions
- **Responsive Design** - Works seamlessly on desktop, tablet, and mobile devices
- **Modern UI** - Glassmorphism design with teal/emerald gradient theme

## Tech Stack

- **Backend**: Flask, Python 3.x, SQLite
- **Frontend**: Tailwind CSS v3.4.19, JavaScript, Webcam.js, Notyf v3.10.0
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

**Students**: Scan your RFID card or manually enter your ID number on the home page to log attendance

**Admins**:
- Login via "Admin Portal"
- Add new students with webcam photo capture
- Edit student information and photos
- Delete student records
- View and clear attendance records
- Search and filter data

## Authors

Justine Paraiso & Real Jhon Palacio
3rd Year IT | IT-ELPYTH Final Project

---

© 2024 | Powered by Flask & Tailwind CSS
