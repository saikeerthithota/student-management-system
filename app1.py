from flask import Flask,render_template,request,redirect,url_for   
import mysql.connector
app=Flask(__name__)
users_data={}
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456",
        database="school_db"
    )
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/student_operations')
def student_operations():
    return render_template('student_operations.html')
@app.route('/academic_section')
def academic_section():
    return render_template('academic_section.html')
@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        rollno = request.form['rollno']
        sname = request.form['sname']
        class1 = request.form['class1']
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO students (rollno, sname, class) VALUES (%s, %s, %s)",
                (rollno, sname, class1)
            )
            conn.commit()
        except Exception as e:
            return f'{e}'
        finally:
            cursor.close()
            conn.close()
        return redirect(url_for('view_students'))
    return render_template('add_student.html')
@app.route('/view_students')
def view_students():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students ORDER BY CAST(rollno AS UNSIGNED) ASC")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('view_student.html', students=students)
@app.route('/update_students', methods=['GET', 'POST'])
def update_students():
    if request.method == 'POST':
        urollno = request.form['urollno']
        us_name = request.form['us_name']
        u_class = request.form['uclass']
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE students SET sname=%s, class=%s WHERE rollno=%s",
            (us_name, u_class, urollno)
        )
        conn.commit()
        updated = cursor.rowcount
        cursor.close()
        conn.close()
        if updated == 0:
            return "Roll Number not found!"
        return redirect(url_for('view_students'))
    return render_template('update_student.html')
@app.route('/delete_student', methods=['GET', 'POST'])
def delete_student():
    if request.method == 'POST':
        drollno = request.form['drollno']
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE rollno=%s", (drollno,))
        conn.commit()
        deleted = cursor.rowcount
        cursor.close()
        conn.close()
        if deleted == 0:
            return "Roll Number not found!"
        return redirect(url_for('view_students'))
    return render_template('delete_student.html')
@app.route("/results_home")
def marks_home():
    return render_template("marks_home.html")
@app.route('/add_student_marks')
def add_student_marks():
    return render_template('addmarks.html')
@app.route("/add_marks_page", methods=["POST"])
def add_marks_page():
    rollno = request.form["rollno"]
    conn = get_db_connection()
    cursor = conn.cursor(buffered=True)
    # ✅ Check student before opening marks page
    cursor.execute("SELECT * FROM students WHERE rollno=%s", (rollno,))
    student = cursor.fetchone()
    cursor.close()
    conn.close()
    if not student:
        return "❌ No student found with this Roll Number!"
    return render_template("add_marks.html", rollno=rollno)
@app.route("/save_marks", methods=["POST"])
def save_marks():
    rollno = request.form["rollno"]
    s1 = int(request.form["s1"])
    s2 = int(request.form["s2"])
    s3 = int(request.form["s3"])
    s4 = int(request.form["s4"])
    s5 = int(request.form["s5"])
    conn = get_db_connection()
    cursor = conn.cursor(buffered=True)
    # ✅ Check student exists
    cursor.execute("SELECT * FROM students WHERE rollno=%s", (rollno,))
    student = cursor.fetchone()
    if not student:
        cursor.close()
        conn.close()
        return "❌ No student found with this Roll Number!"
    total = s1+s2+s3+s4+s5
    percentage = total/5
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    else:
        grade = "Fail"
    # ✅ Check marks already exist
    cursor.execute("SELECT * FROM marks WHERE rollno=%s", (rollno,))
    marks_exist = cursor.fetchone()
    if marks_exist:
        cursor.execute("""
            UPDATE marks
            SET subject1=%s, subject2=%s, subject3=%s,
                subject4=%s, subject5=%s,
                total=%s, percentage=%s, grade=%s
            WHERE rollno=%s
        """, (s1,s2,s3,s4,s5,total,percentage,grade,rollno))
        message = "♻️ Marks Updated Successfully!"
    else:
        cursor.execute(
            "INSERT INTO marks VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)",
            (rollno,s1,s2,s3,s4,s5,total,percentage,grade)
        )
        message = "✅ Marks Added Successfully!"
    conn.commit()
    cursor.close()
    conn.close()
    return render_template("success.html", message=message)
@app.route("/view_marks_page", methods=["POST"])
def view_marks_page():
    rollno = request.form["rollno"]
    conn = get_db_connection()
    cursor = conn.cursor(buffered=True)
    cursor.execute("""
        SELECT s.rollno, s.sname, s.class,
           m.subject1, m.subject2, m.subject3, m.subject4, m.subject5,
           (m.subject1 + m.subject2 + m.subject3 + m.subject4 + m.subject5) AS total,
           ROUND((m.subject1 + m.subject2 + m.subject3 + m.subject4 + m.subject5)/5,2) AS percentage,
           m.grade
    FROM students s
    JOIN marks m ON s.rollno = m.rollno
    WHERE s.rollno = %s
    """, (rollno,))
    data = cursor.fetchone()
    cursor.close()
    conn.close()
    if not data:
        return "❌ No result found for this Roll Number!"
    return render_template("view_marks.html", data=data)
@app.route("/view_all_results")
def view_all_results():
    conn = get_db_connection()
    cursor = conn.cursor(buffered=True)
    cursor.execute("""
        SELECT s.rollno, s.sname, s.class,
               m.subject1, m.subject2, m.subject3, m.subject4, m.subject5,
               (m.subject1 + m.subject2 + m.subject3 + m.subject4 + m.subject5) AS total,
               ROUND((m.subject1 + m.subject2 + m.subject3 + m.subject4 + m.subject5)/5,2) AS percentage,
               m.grade
        FROM students s
        JOIN marks m ON s.rollno = m.rollno
        ORDER BY s.class, percentage DESC
    """)
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    if not results:
        return "❌ No results available!"
    return render_template("view_students_marks.html", results=results)
@app.route("/school_toppers")
def school_toppers():
    conn = get_db_connection()
    cursor = conn.cursor(buffered=True)
    cursor.execute("""
    SELECT s.rollno, s.sname, s.class,
           ROUND((m.subject1+m.subject2+m.subject3+m.subject4+m.subject5)/5,2) AS percentage
    FROM students s
    INNER JOIN marks m ON s.rollno = m.rollno
    ORDER BY percentage DESC
    LIMIT 3
    """)
    toppers = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("school_toppers.html", toppers=toppers)
@app.route("/class_toppers")
def class_toppers():
    conn = get_db_connection()
    cursor = conn.cursor(buffered=True)
    cursor.execute("""
    SELECT s.class, s.rollno, s.sname,
           ROUND((m.subject1+m.subject2+m.subject3+m.subject4+m.subject5)/5,2) AS percentage
    FROM students s
    INNER JOIN marks m ON s.rollno = m.rollno
    ORDER BY s.class, percentage DESC
    """)
    rows = cursor.fetchall()
    class_top = {}
    for row in rows:
        cls = row[0]
        if cls not in class_top:
            class_top[cls] = []
        if len(class_top[cls]) < 3:
            class_top[cls].append(row)
    return render_template("class_toppers.html", class_top=class_top)
if __name__ == "__main__":
    app.run(debug=True)