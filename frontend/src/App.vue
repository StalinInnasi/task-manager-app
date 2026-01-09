<template>
  <div id="app">
    <header>
      <h1>Task Manager</h1>
      <p>A simple task management app built with Vue 3 + FastAPI</p>
    </header>

    <main>
      <!-- Task creation form -->
      <TaskForm @taskCreated="handleTaskCreated" />

      <!-- Task list -->
      <TaskList
        :tasks="tasks"
        :loading="loading"
        :error="error"
        @taskUpdated="handleTaskUpdated"
        @taskDeleted="handleTaskDeleted"
      />
    </main>
  </div>
</template>

<script setup>
/**
 * App.vue - Root Component
 *
 * Vue 3 Composition API:
 * - ref() creates reactive state
 * - onMounted() runs code when component is mounted (like useEffect in React)
 * - Child components communicate via props (down) and events (up)
 *
 * Data Flow:
 * 1. App.vue fetches tasks from FastAPI on mount
 * 2. Passes tasks to TaskList via props
 * 3. TaskForm emits 'taskCreated' event → App refreshes list
 * 4. TaskList emits 'taskUpdated/taskDeleted' → App refreshes list
 */

import { ref, onMounted } from 'vue'
import TaskForm from './components/TaskForm.vue'
import TaskList from './components/TaskList.vue'
import { taskApi } from './services/api'

// Reactive state
// Similar to: useState() in React or properties in Angular components
const tasks = ref([])
const loading = ref(false)
const error = ref(null)

/**
 * Fetch all tasks from FastAPI backend
 * Calls: GET /tasks → router.get('/') → TaskService.get_all_tasks()
 */
const fetchTasks = async () => {
  try {
    loading.value = true
    error.value = null

    // API call: GET http://localhost:8000/tasks/
    const data = await taskApi.getAllTasks()
    tasks.value = data
  } catch (err) {
    error.value = 'Failed to load tasks. Make sure the backend is running.'
    console.error('Error fetching tasks:', err)
  } finally {
    loading.value = false
  }
}

/**
 * Handle task created event from TaskForm
 * Refreshes the task list to show the new task
 */
const handleTaskCreated = () => {
  fetchTasks() // Refresh the list
}

/**
 * Handle task updated event from TaskList
 * Refreshes the task list to show updated status
 */
const handleTaskUpdated = () => {
  fetchTasks() // Refresh the list
}

/**
 * Handle task deleted event from TaskList
 * Refreshes the task list to remove deleted task
 */
const handleTaskDeleted = () => {
  fetchTasks() // Refresh the list
}

/**
 * Lifecycle hook: runs when component is mounted
 * Similar to: useEffect(() => {}, []) in React or ngOnInit() in Angular
 */
onMounted(() => {
  fetchTasks() // Load tasks when app starts
})
</script>

<style>
/* Global styles */
* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen,
    Ubuntu, Cantarell, sans-serif;
  background: #f5f5f5;
  color: #333;
}

#app {
  max-width: 800px;
  margin: 0 auto;
  padding: 40px 20px;
}

header {
  text-align: center;
  margin-bottom: 40px;
}

header h1 {
  font-size: 36px;
  color: #4CAF50;
  margin-bottom: 10px;
}

header p {
  color: #666;
  font-size: 16px;
}
</style>
