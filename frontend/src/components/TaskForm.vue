<template>
  <!-- Task creation form -->
  <div class="task-form">
    <h2>Create New Task</h2>

    <form @submit.prevent="handleSubmit">
      <!-- Title input -->
      <div class="form-group">
        <label for="title">Title:</label>
        <input
          id="title"
          v-model="form.title"
          type="text"
          placeholder="Enter task title"
          required
        />
      </div>

      <!-- Description input -->
      <div class="form-group">
        <label for="description">Description:</label>
        <textarea
          id="description"
          v-model="form.description"
          placeholder="Enter task description (optional)"
          rows="3"
        ></textarea>
      </div>

      <!-- Submit button -->
      <button type="submit" :disabled="loading">
        {{ loading ? 'Creating...' : 'Create Task' }}
      </button>

      <!-- Error message -->
      <p v-if="error" class="error">{{ error }}</p>
    </form>
  </div>
</template>

<script setup>
/**
 * TaskForm Component (Composition API)
 *
 * Vue 3 Composition API uses:
 * - ref() for reactive state (like useState in React)
 * - defineEmits() to emit events to parent
 *
 * Similar to: A React functional component with hooks
 */

import { ref } from 'vue'
import { taskApi } from '../services/api'

// Emit custom events to parent component
// Similar to: @Output() in Angular or props.onTaskCreated in React
const emit = defineEmits(['taskCreated'])

// Reactive state using ref()
// Similar to: const [form, setForm] = useState({...}) in React
const form = ref({
  title: '',
  description: '',
})

const loading = ref(false)
const error = ref(null)

/**
 * Handle form submission
 * Makes API call to create task, then notifies parent component
 */
const handleSubmit = async () => {
  try {
    loading.value = true
    error.value = null

    // Call FastAPI backend: POST /tasks
    // This triggers: router.post('/') → TaskService.create_task() → Database
    const newTask = await taskApi.createTask({
      title: form.value.title,
      description: form.value.description,
      status: 'pending', // Default status
    })

    // Emit event to parent component (App.vue)
    // Parent will refresh the task list
    emit('taskCreated', newTask)

    // Reset form
    form.value.title = ''
    form.value.description = ''
  } catch (err) {
    error.value = 'Failed to create task. Please try again.'
    console.error('Error creating task:', err)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.task-form {
  background: #f9f9f9;
  padding: 20px;
  border-radius: 8px;
  margin-bottom: 30px;
}

h2 {
  margin-top: 0;
  color: #333;
}

.form-group {
  margin-bottom: 15px;
}

label {
  display: block;
  margin-bottom: 5px;
  color: #555;
  font-weight: 500;
}

input,
textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
  font-family: inherit;
}

input:focus,
textarea:focus {
  outline: none;
  border-color: #4CAF50;
}

button {
  background: #4CAF50;
  color: white;
  padding: 12px 24px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
  font-weight: 500;
}

button:hover:not(:disabled) {
  background: #45a049;
}

button:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.error {
  color: #f44336;
  margin-top: 10px;
}
</style>
