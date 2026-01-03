from sqlite3 import connect, Row
database: str = "database/admin.db"


def dbconnect():
    db = connect(database)
    db.row_factory = Row
    return db
    
def validate_user(username, password):
    sql = "SELECT * FROM users WHERE username = ? AND password = ?"
    db = dbconnect()
    cursor = db.cursor()
    cursor.execute(sql, (username, password))
    data = cursor.fetchall()
    cursor.close()
    db.close()
    return [dict(row) for row in data]
    
    
def get_students():
    sql = "SELECT idno, lastname, firstname, course, level, picture FROM students"
    db = dbconnect()
    cursor = db.cursor()
    cursor.execute(sql)
    data = cursor.fetchall()
    cursor.close()
    db.close()
    # Convert row objects to list of dictionaries
    students = []
    for row in data:
        students.append({
            'idno': row['idno'],       
            'lastname': row['lastname'],
            'firstname': row['firstname'],
            'course': row['course'],
            'level': row['level'],
            'picture': row['picture'] or ''  # Ensure picture is never None
        })
    return students
    
def save_student(idno, lastname, firstname, course, level, picture=None):
    sql = "INSERT INTO students (idno, lastname, firstname, course, level, picture) VALUES (?, ?, ?, ?, ?, ?)"
    db = dbconnect()
    cursor = db.cursor()
    try:
        cursor.execute(sql, (idno, lastname, firstname, course, level, picture))
        db.commit()
        return True
    except Exception as e:
        print(f"Error saving student: {e}")
        db.rollback()
        return False
    finally:
        cursor.close()
        db.close()

def update_student(idno, lastname, firstname, course, level, picture=None):
    if picture:
        sql = "UPDATE students SET lastname = ?, firstname = ?, course = ?, level = ?, picture = ? WHERE idno = ?"
        params = (lastname, firstname, course, level, picture, idno)
    else:
        sql = "UPDATE students SET lastname = ?, firstname = ?, course = ?, level = ? WHERE idno = ?"
        params = (lastname, firstname, course, level, idno)

    db = dbconnect()
    cursor = db.cursor()
    try:
        cursor.execute(sql, params)
        db.commit()
        return True
    except Exception as e:
        print(f"Error updating student: {e}")
        db.rollback()
        return False
    finally:
        cursor.close()
        db.close()
        

def delete_student(idno):
    sql = "DELETE FROM students WHERE idno = ?"
    db = dbconnect()
    cursor = db.cursor()
    try:
        cursor.execute(sql, (idno,))
        db.commit()
        return True
    except Exception as e:
        print(f"Error deleting student: {e}")
        db.rollback()
        return False
    finally:
        cursor.close()
        db.close()
        

def get_student_by_idno(idno):
    sql = "SELECT * FROM students WHERE idno = ?"
    db = dbconnect()
    cursor = db.cursor()
    cursor.execute(sql, (idno,))
    student = cursor.fetchone()
    cursor.close()
    db.close()
    return dict(student) if student else None

def save_attendance(idno, lastname, firstname, course, level):
    sql = """
    INSERT INTO attendance 
    (idno, lastname, firstname, course, level, time_logged) 
    VALUES (?, ?, ?, ?, ?, strftime('%Y-%m-%d %I:%M %p', 'now', 'localtime'))
    """
    db = dbconnect()
    cursor = db.cursor()
    try:
        cursor.execute(sql, (idno, lastname, firstname, course, level))
        db.commit()
        return True
    except Exception as e:
        print(f"Error saving attendance: {e}")
        db.rollback()
        return False
    finally:
        cursor.close()
        db.close()

def get_attendance_records():
    sql = "SELECT * FROM attendance ORDER BY time_logged DESC"
    db = dbconnect()
    cursor = db.cursor()
    cursor.execute(sql)
    data = cursor.fetchall()
    cursor.close()
    db.close()

    # Convert Row objects to dictionaries
    records = []
    for row in data:
        record = dict(row)
        print(record)  # Add this for debugging
        records.append(record)

    return records

def delete_attendance(record_id):
    """Delete a single attendance record by ID"""
    sql = "DELETE FROM attendance WHERE attendance_id = ?"
    db = dbconnect()
    cursor = db.cursor()
    try:
        cursor.execute(sql, (record_id,))
        db.commit()
        return True
    except Exception as e:
        print(f"Error deleting attendance record: {e}")
        db.rollback()
        return False
    finally:
        cursor.close()
        db.close()

def clear_all_attendance():
    """Delete all attendance records"""
    sql = "DELETE FROM attendance"
    db = dbconnect()
    cursor = db.cursor()
    try:
        cursor.execute(sql)
        db.commit()
        return True
    except Exception as e:
        print(f"Error clearing attendance records: {e}")
        db.rollback()
        return False
    finally:
        cursor.close()
        db.close()