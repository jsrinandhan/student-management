import axios from 'axios';
import { Student, StudentCreate, StudentUpdate } from '../types/student';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const studentService = {
  // Get all students
  getAllStudents: async (): Promise<Student[]> => {
    const response = await api.get('/api/students');
    return response.data;
  },

  // Get student by ID
  getStudentById: async (id: number): Promise<Student> => {
    const response = await api.get(`/api/students/${id}`);
    return response.data;
  },

  // Create new student
  createStudent: async (student: StudentCreate): Promise<{message: string, id: number}> => {
    const response = await api.post('/api/students', student);
    return response.data;
  },

  // Update student
  updateStudent: async (id: number, student: StudentUpdate): Promise<{message: string, id: number}> => {
    const response = await api.put(`/api/students/${id}`, student);
    return response.data;
  },

  // Delete student
  deleteStudent: async (id: number): Promise<void> => {
    await api.delete(`/api/students/${id}`);
  },

  // Search students
  searchStudents: async (query: string): Promise<Student[]> => {
    const response = await api.get(`/api/students/search?q=${encodeURIComponent(query)}`);
    return response.data;
  },
};
