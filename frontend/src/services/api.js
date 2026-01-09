/**
 * API Service Layer
 * Handles all HTTP calls to the FastAPI backend
 *
 * Similar to: An Angular service or a custom API client in React
 * Like: Injectable service with HttpClient in Angular
 */

import axios from 'axios'

// Base URL for the FastAPI backend
// const API_BASE_URL = 'http://localhost:8000'
const API_BASE_URL = import.meta.env.VITE_API_URL || '/api'

// Create axios instance with default config
// Similar to: creating an HttpClient with interceptors
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

/**
 * Task API methods
 * Each method corresponds to a FastAPI endpoint
 */
export const taskApi = {
  /**
   * GET /tasks - Fetch all tasks
   * Calls: FastAPI router.get('/') in tasks.py
   */
  async getAllTasks() {
    const response = await apiClient.get('/tasks/')
    return response.data
  },

  /**
   * GET /tasks/{id} - Fetch a single task
   * Calls: FastAPI router.get('/{task_id}') in tasks.py
   */
  async getTaskById(id) {
    const response = await apiClient.get(`/tasks/${id}`)
    return response.data
  },

  /**
   * POST /tasks - Create a new task
   * Calls: FastAPI router.post('/') in tasks.py
   *
   * @param {Object} taskData - { title, description, status }
   */
  async createTask(taskData) {
    const response = await apiClient.post('/tasks/', taskData)
    return response.data
  },

  /**
   * PATCH /tasks/{id} - Update a task
   * Calls: FastAPI router.patch('/{task_id}') in tasks.py
   *
   * @param {number} id - Task ID
   * @param {Object} updates - Partial task data to update
   */
  async updateTask(id, updates) {
    const response = await apiClient.patch(`/tasks/${id}`, updates)
    return response.data
  },

  /**
   * DELETE /tasks/{id} - Delete a task
   * Calls: FastAPI router.delete('/{task_id}') in tasks.py
   */
  async deleteTask(id) {
    await apiClient.delete(`/tasks/${id}`)
  },
}

/**
 * REQUEST FLOW (Frontend → Backend):
 *
 * 1. User clicks "Create Task" in Vue component
 * 2. Component calls: taskApi.createTask({ title: '...', ... })
 * 3. Axios sends HTTP POST to: http://localhost:8000/tasks/
 * 4. FastAPI receives request at router.post('/') in tasks.py
 * 5. Request body is validated against TaskCreate Pydantic schema
 * 6. Router calls TaskService.create_task()
 * 7. Service saves to database via SQLAlchemy
 * 8. FastAPI returns TaskResponse (JSON)
 * 9. Axios receives response
 * 10. Vue component updates UI with new task
 */
