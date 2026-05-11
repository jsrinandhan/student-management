# Student Management System

A full-stack web application for managing student records with React frontend, Python backend, and MySQL database.

## Features

- Add new students
- Edit existing student information
- Delete student records
- Search students by name, email, or ID
- Modern, responsive UI with advanced CSS

## Tech Stack

- **Frontend**: React 18, TailwindCSS, Lucide Icons
- **Backend**: Python FastAPI
- **Database**: MySQL
- **Styling**: TailwindCSS with modern design patterns

## Project Structure

```
student-operations/
├── backend/          # Python FastAPI backend
├── frontend/         # React frontend
├── database/         # Database schema and migrations
└── README.md
```

## Setup Instructions

### Backend Setup
1. Navigate to `backend/`
2. Install dependencies: `pip install -r requirements.txt`
3. Set up MySQL database
4. Run the server: `uvicorn main:app --reload`

### Frontend Setup
1. Navigate to `frontend/`
2. Install dependencies: `npm install`
3. Start development server: `npm start`

## API Endpoints

- `GET /api/students` - Get all students
- `POST /api/students` - Create new student
- `GET /api/students/{id}` - Get student by ID
- `PUT /api/students/{id}` - Update student
- `DELETE /api/students/{id}` - Delete student
- `GET /api/students/search?q={query}` - Search students
