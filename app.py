from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from dbhelper import *
import base64
import os
import uuid
from datetime import datetime

app= Flask(__name__)
app.secret_key="!@#!@#$"

uploadfolder: str = "static/images/students"
app.config['UPLOAD_FOLDER'] = uploadfolder

@app.route("/admin",methods=['POST'])
def validateuser()->None:
    username:str = request.form['username']
    password:str = request.form['password']
    #
    if len(validate_user(username,password))>0:
        flash("LOGIN SUCCESSFUL !")
        return redirect(url_for('studentslist'))
    else:
        flash("LOGIN FAILED !")
        # Pass an empty flash parameter to avoid rendering default flashes in login template
        return redirect(url_for('login'))

@app.route('/cam')
def cam():
    return render_template('cam.html', pagetitle="STUDENT")
    
      
@app.route("/studentslist")
def studentslist():
    students = get_students()
    return render_template("studentlist.html", pagetitle="STUDENT LIST", students=students, base64=base64) 


@app.route("/addstudent", methods=['POST'])
def addstudent():
    try:
        idno = request.form.get('IDNO')
        lastname = request.form.get('LASTNAME')
        firstname = request.form.get('FIRSTNAME')
        course = request.form.get('COURSE')
        level = request.form.get('LEVEL')
        image_data = request.form.get('image')
        
        if image_data:
            if image_data.startswith('data:image'):
                image_data = image_data.split(',')[1]
            
            # Generate a unique filename
            filename = f"{idno}_{uuid.uuid4()}.png"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # Ensure the upload folder exists
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            
            # Decode and save the image
            with open(filepath, 'wb') as f:
                f.write(base64.b64decode(image_data))
            
            # Store the filename in the database instead of binary data
            picture = filename
        else:
            picture = None
        
        if save_student(idno, lastname, firstname, course, level, picture):
            flash("Student added successfully!")
            return redirect(url_for('studentslist'))
        else:
            flash("Failed to add student.")
            return redirect(url_for('cam'))
    except Exception as e:
        # Log the error
        print(f"Error in addstudent: {e}")
        flash(f"An error occurred: {e}")
        return redirect(url_for('cam'))


@app.route("/updatestudent", methods=['POST'])
def updatestudent():
    try:
        idno = request.form.get('idno')
        lastname = request.form.get('lastname')
        firstname = request.form.get('firstname')
        course = request.form.get('course')
        level = request.form.get('level')
        image_data = request.form.get('image')

        picture = None
        if image_data:
            if image_data.startswith('data:image'):
                image_data = image_data.split(',')[1]

            # Generate a unique filename
            filename = f"{idno}_{uuid.uuid4()}.png"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)

            # Ensure the upload folder exists
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

            # Decode and save the image
            with open(filepath, 'wb') as f:
                f.write(base64.b64decode(image_data))

            picture = filename

        if update_student(idno, lastname, firstname, course, level, picture):
            flash("Student updated successfully!")
            return redirect(url_for('studentslist'))
        else:
            flash("Failed to update student.")
            return redirect(url_for('studentslist'))
    except Exception as e:
        # Log the error
        print(f"Error in updatestudent: {e}")
        flash(f"An error occurred: {e}")
        return redirect(url_for('studentslist'))   


@app.route("/deletestudent/<int:idno>")
def deletestudent(idno):
    try:
        if delete_student(idno):
            flash("Student deleted successfully!")
        else:
            flash("Failed to delete student.")
        return redirect(url_for('studentslist'))
    except Exception as e:
        print(f"Error in deletestudent: {e}")
        flash(f"An error occurred: {e}")
        return redirect(url_for('studentslist'))


@app.route("/check_id", methods=['POST'])
def check_id():
    try:
        idno = request.form.get('idno')
        # Find student by ID
        student = get_student_by_idno(idno)
        
        if student:
            # Save attendance record
            save_result = save_attendance(
                student['idno'], 
                student['lastname'], 
                student['firstname'], 
                student['course'], 
                student['level']
            )
            
            return jsonify({
                'status': 'success', 
                'student': student,
                'attendance_saved': save_result
            })
        else:
            return jsonify({
                'status': 'not_registered', 
                'message': 'Student not registered'
            })
    except Exception as e:
        print(f"Error in check_id: {e}")
        return jsonify({
            'status': 'error', 
            'message': 'An unexpected error occurred'
        })


@app.route("/attendance")
def attendance()->None:
    records = get_attendance_records()
    return render_template("attendance.html",pagetitle="ATTENDANCE CHECKER", records=records)

@app.route("/deleteattendance/<int:record_id>")
def deleteattendance(record_id):
    try:
        if delete_attendance(record_id):
            flash("Attendance record deleted successfully!")
        else:
            flash("Failed to delete attendance record.")
        return redirect(url_for('attendance'))
    except Exception as e:
        print(f"Error in deleteattendance: {e}")
        flash(f"An error occurred: {e}")
        return redirect(url_for('attendance'))

@app.route("/clearattendance")
def clearattendance():
    try:
        if clear_all_attendance():
            flash("All attendance records cleared successfully!")
        else:
            flash("Failed to clear attendance records.")
        return redirect(url_for('attendance'))
    except Exception as e:
        print(f"Error in clearattendance: {e}")
        flash(f"An error occurred: {e}")
        return redirect(url_for('attendance'))    

 
@app.route("/admin", methods=['GET'])
def login()->None:
    return render_template("login.html",pagetitle="ADMIN LOGIN")
 
 
@app.route("/logout")
def logout():
    flash("LOGOUT SUCCESSFULLY!")
    return redirect(url_for('index'))

@app.route("/")
def index()->None:
    return render_template("checker.html",pagetitle="CHECKER ATTENDANCE")

if __name__=="__main__":
    app.run(debug=True)