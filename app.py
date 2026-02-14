from flask import Flask, request, render_template, redirect
import sqlite3
app= Flask(__name__)
def create_db():
    conn= sqlite3.connect("simple.db")
    cursor= conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS StudentData(
        id INTEGER PRIMARY KEY ,
        name TEXT,
        F_name TEXT,
        RollNo INTEGER,
        Department TEXT,
        CGPA FLOAT)""")
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("home.html")    
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method=="POST":
        name= request.form["name"]
        F_name= request.form["f-name"]
        RollNo= request.form["rollNo"]
        Department= request.form["dept"]
        cgpa= request.form["cgpa"]
        
        conn= sqlite3.connect("simple.db")
        cursor= conn.cursor()
        cursor.execute("""INSERT INTO StudentData(name, F_name, RollNo, Department, CGPA) VALUES(?,?,?,?,?)""", (name, F_name,  RollNo,Department, cgpa))
        
        conn.commit()
        conn.close()
        return redirect("/view")
    return render_template("add.html")
@app.route("/view")
def  show():
    conn= sqlite3.connect("simple.db")
    cursor= conn.cursor()
    cursor.execute("""SELECT * FROM StudentData""") 
    data= cursor.fetchall()
    
    return render_template("data.html", data=data)    
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn= sqlite3.connect("simple.db")
    cursor=conn.cursor()
    if request.method== "GET":
       cursor.execute("""SELECT *FROM StudentData
                      WHERE id=?""", (id,))
       data= cursor.fetchone()
       if data is None:
           return "Student not found"
       return render_template("edit.html", data=data)
    
    if request.method=="POST":
        name= request.form["name"]
        F_name= request.form["f-name"]
        RollNo= request.form["rollNo"]
        Department= request.form["dept"]
        cgpa= request.form["cgpa"]
        cursor.execute("""UPDATE StudentData
                       SET name= ?, F_name= ?, RollNo=?, Department=?,cgpa=? 
                       WHERE id= ?""", (name, F_name, RollNo, Department, cgpa,  id))
    conn.commit()
    conn.close()
    return redirect("/view")
@app.route("/remove/<int:id>")
def remove(id):
    conn= sqlite3.connect("simple.db")
    cursor= conn.cursor()
    cursor.execute("""DELETE FROM StudentData
                   WHERE id=?""", (id,))
    conn.commit()
    conn.close()
    return redirect("/view")
if __name__=="__main__":
    create_db()
    app.run(debug=True)