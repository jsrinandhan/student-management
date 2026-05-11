from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import mysql.connector
from mysql.connector import Error
from models import StudentCreate, StudentUpdate, StudentResponse
from database import db
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Student Management API", version="1.0.0")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def init_database():
    try:
        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', '')
        )
        cursor = connection.cursor()
        
        # Create database if not exists
        cursor.execute("CREATE DATABASE IF NOT EXISTS student_management")
        cursor.execute("USE student_management")
        
        # Create students table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            first_name VARCHAR(100) NOT NULL,
            last_name VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            phone VARCHAR(20) NOT NULL,
            date_of_birth DATE NOT NULL,
            address TEXT NOT NULL,
            course VARCHAR(100) NOT NULL,
            year INT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
        )
        """
        cursor.execute(create_table_query)
        connection.commit()
        
    except Error as e:
        raise e
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

@app.on_event("startup")
async def startup_event():
    init_database()

@app.get("/")
async def root():
    return {"message": "Student Management API"}

@app.get("/api/students")
async def get_all_students():
    try:
        query = "SELECT *, DATE_FORMAT(date_of_birth, '%Y-%m-%d') as date_of_birth, DATE_FORMAT(created_at, '%Y-%m-%d %H:%i:%s') as created_at, DATE_FORMAT(updated_at, '%Y-%m-%d %H:%i:%s') as updated_at FROM students ORDER BY created_at DESC"
        students = db.execute_query(query)
        return students
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/students/{student_id}")
async def get_student(student_id: int):
    try:
        query = "SELECT * FROM students WHERE id = %s"
        params = (student_id,)
        students = db.execute_query(query, params)
        
        if not students:
            raise HTTPException(status_code=404, detail="Student not found")
        
        return students[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/students")
async def create_student(student: StudentCreate):
    try:
        query = """
        INSERT INTO students (first_name, last_name, email, phone, date_of_birth, address, course, year)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            student.first_name,
            student.last_name,
            student.email,
            student.phone,
            student.date_of_birth,
            student.address,
            student.course,
            student.year
        )
        
        student_id = db.execute_query(query, params)
        
        if not student_id:
            raise HTTPException(status_code=500, detail="Failed to create student - no ID returned")
        
        return {"message": "Student created successfully", "id": student_id}
    except mysql.connector.IntegrityError as e:
        if "Duplicate entry" in str(e):
            raise HTTPException(status_code=409, detail="A student with this email already exists")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/api/students/{student_id}")
async def update_student(student_id: int, student: StudentUpdate):
    try:
        # Build dynamic update query
        update_fields = []
        params = []
        
        for field, value in student.dict(exclude_unset=True).items():
            update_fields.append(f"{field} = %s")
            params.append(value)
        
        if not update_fields:
            raise HTTPException(status_code=400, detail="No fields to update")
        
        params.append(student_id)
        query = f"UPDATE students SET {', '.join(update_fields)} WHERE id = %s"
        
        db.execute_query(query, params)
        
        return {"message": "Student updated successfully", "id": student_id}
    except HTTPException:
        raise
    except mysql.connector.IntegrityError as e:
        if "Duplicate entry" in str(e):
            raise HTTPException(status_code=409, detail="A student with this email already exists")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/students/{student_id}")
async def delete_student(student_id: int):
    try:
        # Check if student exists and delete in one query
        query = "DELETE FROM students WHERE id = %s"
        params = (student_id,)
        
        rows_affected = db.execute_query(query, params)
        
        if rows_affected == 0:
            raise HTTPException(status_code=404, detail="Student not found")
        
        return {"message": "Student deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/students/search", response_model=List[StudentResponse])
async def search_students(q: str = Query(..., min_length=1)):
    try:
        query = """
        SELECT *, DATE_FORMAT(date_of_birth, '%Y-%m-%d') as date_of_birth, DATE_FORMAT(created_at, '%Y-%m-%d %H:%i:%s') as created_at, DATE_FORMAT(updated_at, '%Y-%m-%d %H:%i:%s') as updated_at FROM students 
        WHERE first_name LIKE %s 
           OR last_name LIKE %s 
           OR email LIKE %s 
           OR course LIKE %s
        ORDER BY created_at DESC
        """
        search_pattern = f"%{q}%"
        params = (search_pattern, search_pattern, search_pattern, search_pattern)
        
        students = db.execute_query(query, params)
        return students
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
