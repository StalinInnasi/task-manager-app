<template>
  <!-- Task list display -->
  <div class="task-list">
    <h2>Tasks ({{ tasks.length }})</h2>

    <!-- Loading state -->
    <p v-if="loading" class="loading">Loading tasks...</p>

    <!-- Error state -->
    <p v-else-if="error" class="error">{{ error }}</p>

    <!-- Empty state -->
    <p v-else-if="tasks.length === 0" class="empty">
      No tasks yet. Create one above!
    </p>

    <!-- Task items -->
    <div v-else class="tasks">
      <div
        v-for="task in tasks"
        :key="task.id"
        class="task-item"
        :class="{ completed: task.status === 'completed' }"
      >
        <!-- Task content -->
        <div class="task-content">
          <h3>{{ task.title }}</h3>
          <p v-if="task.description">{{ task.description }}</p>
          <span class="status-badge" :class="task.status">
            {{ task.status }}
          </span>
        </div>

        <!-- Task actions -->
        <div class="task-actions">
          <!-- Mark as completed button (only show if pending) -->
          <button
            v-if="task.status === 'pending'"
            @click="markAsCompleted(task.id)"
            class="btn-complete"
          >
            Mark Complete
          </button>

          <!-- Delete button -->
          <button
            @click="deleteTask(task.id)"
            class="btn-delete"
          >
            Delete
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
/**
 * TaskList Component (Composition API)
 *
 * Receives tasks from parent via props
 * Emits events when tasks are updated or deleted
 *
 * Similar to: A React component with props and event handlers
 */

import { ref } from 'vue'
import { taskApi } from '../services/api'

// Props: receive data from parent component
// Similar to: props in React or @Input() in Angular
const props = defineProps({
  tasks: {
    type: Array,
    required: true,
  },
  loading: {
    type: Boolean,
    default: false,
  },
  error: {
    type: String,
    default: null,
  },
})

// Emit events to parent
// Similar to: @Output() in Angular or callback props in React
const emit = defineEmits(['taskUpdated', 'taskDeleted'])

/**
 * Mark a task as completed
 * Calls FastAPI: PATCH /tasks/{id}
 */
const markAsCompleted = async (taskId) => {
  try {
    // Call backend: router.patch('/{task_id}') → TaskService.update_task()
    const updatedTask = await taskApi.updateTask(taskId, {
      status: 'completed',
    })

    // Notify parent component to refresh the list
    emit('taskUpdated', updatedTask)
  } catch (err) {
    console.error('Error updating task:', err)
    alert('Failed to update task')
  }
}

/**
 * Delete a task
 * Calls FastAPI: DELETE /tasks/{id}
 */
const deleteTask = async (taskId) => {
  if (!confirm('Are you sure you want to delete this task?')) {
    return
  }

  try {
    // Call backend: router.delete('/{task_id}') → TaskService.delete_task()
    await taskApi.deleteTask(taskId)

    // Notify parent component to refresh the list
    emit('taskDeleted', taskId)
  } catch (err) {
    console.error('Error deleting task:', err)
    alert('Failed to delete task')
  }
}
</script>

<style scoped>
.task-list {
  margin-top: 20px;
}

h2 {
  color: #333;
  margin-bottom: 20px;
}

.loading,
.empty {
  color: #666;
  font-style: italic;
}

.error {
  color: #f44336;
}

.tasks {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.task-item {
  background: white;
  padding: 20px;
  border-radius: 8px;
  border: 2px solid #e0e0e0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  transition: border-color 0.3s;
}

.task-item:hover {
  border-color: #4CAF50;
}

.task-item.completed {
  opacity: 0.7;
  background: #f5f5f5;
}

.task-item.completed h3 {
  text-decoration: line-through;
  color: #999;
}

.task-content {
  flex: 1;
}

.task-content h3 {
  margin: 0 0 8px 0;
  color: #333;
  font-size: 18px;
}

.task-content p {
  margin: 0 0 10px 0;
  color: #666;
  font-size: 14px;
}

.status-badge {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
  text-transform: uppercase;
}

.status-badge.pending {
  background: #fff3cd;
  color: #856404;
}

.status-badge.completed {
  background: #d4edda;
  color: #155724;
}

.task-actions {
  display: flex;
  gap: 10px;
}

.btn-complete,
.btn-delete {
  padding: 8px 16px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
}

.btn-complete {
  background: #4CAF50;
  color: white;
}

.btn-complete:hover {
  background: #45a049;
}

.btn-delete {
  background: #f44336;
  color: white;
}

.btn-delete:hover {
  background: #da190b;
}
</style>
