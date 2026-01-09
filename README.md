# Task Manager - FastAPI + Vue 3

A simple, clean task management application built as a learning reference for developers coming from Node.js/NestJS background.

## Tech Stack

**Backend:**
- Python 3.10+
- FastAPI (web framework)
- SQLAlchemy (ORM)
- SQLite (database)
- Pydantic (validation)

**Frontend:**
- Vue 3 (Composition API)
- Vite (build tool)
- Axios (HTTP client)

## Project Structure

```
task-manager-app/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point (like main.ts in NestJS)
│   │   ├── database.py          # Database config (like TypeORM config)
│   │   ├── models/
│   │   │   └── task.py          # SQLAlchemy models (like TypeORM entities)
│   │   ├── schemas/
│   │   │   └── task.py          # Pydantic DTOs (like NestJS DTOs)
│   │   ├── services/
│   │   │   └── task_service.py  # Business logic (like NestJS services)
│   │   └── routers/
│   │       └── tasks.py         # API routes (like NestJS controllers)
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── App.vue              # Root component
    │   ├── main.js              # Vue app entry point
    │   ├── components/
    │   │   ├── TaskForm.vue     # Create task form
    │   │   └── TaskList.vue     # Display tasks
    │   └── services/
    │       └── api.js           # Axios API client
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## Quick Start

### 1. Backend Setup (FastAPI)

```bash
# Navigate to backend directory
cd task-manager-app/backend

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the FastAPI server
uvicorn app.main:app --reload --port 8000
```

The backend will run at: http://localhost:8000
- API docs (Swagger): http://localhost:8000/docs
- Alternative docs (ReDoc): http://localhost:8000/redoc

### 2. Frontend Setup (Vue 3)

Open a new terminal:

```bash
# Navigate to frontend directory
cd task-manager-app/frontend

# Install dependencies
npm install

# Run the Vue dev server
npm run dev
```

The frontend will run at: http://localhost:5173

### 3. Use the App

1. Open http://localhost:5173 in your browser
2. Create tasks using the form
3. View all tasks in the list
4. Mark tasks as completed
5. Delete tasks

## Request Lifecycle Explained

### Creating a Task (End-to-End Flow)

**Frontend (Vue) →**
1. User fills form in `TaskForm.vue` and clicks "Create Task"
2. `handleSubmit()` is called
3. Calls `taskApi.createTask()` in `api.js`
4. Axios sends `POST http://localhost:8000/tasks/` with JSON body

**Backend (FastAPI) →**
5. Request hits `@router.post("/")` in `routers/tasks.py`
6. FastAPI validates request body against `TaskCreate` Pydantic schema
7. Database session is injected via `Depends(get_db)`
8. Router calls `TaskService.create_task()`
9. Service creates new `Task` model instance
10. SQLAlchemy saves to SQLite database
11. Service returns the saved task
12. FastAPI validates response against `TaskResponse` schema
13. Returns JSON response with HTTP 201

**Frontend (Vue) ←**
14. Axios receives response
15. `TaskForm` emits `taskCreated` event to parent (`App.vue`)
16. `App.vue` calls `fetchTasks()` to refresh the list
17. UI updates with new task

## Key Concepts: FastAPI vs NestJS

### Architecture Comparison

| Concept | FastAPI | NestJS |
|---------|---------|--------|
| **Routing** | `@router.get()` decorator | `@Get()` decorator in controllers |
| **Dependency Injection** | `Depends(get_db)` | Constructor injection |
| **Validation** | Pydantic schemas | class-validator DTOs |
| **ORM** | SQLAlchemy | TypeORM |
| **Service Layer** | Python classes with static methods | `@Injectable()` classes |
| **Async Support** | `async def` | `async` functions |
| **API Docs** | Auto-generated Swagger | Requires @nestjs/swagger decorators |

### Code Mapping Examples

**NestJS Controller:**
```typescript
@Controller('tasks')
export class TaskController {
  constructor(private taskService: TaskService) {}

  @Post()
  async create(@Body() createTaskDto: CreateTaskDto) {
    return this.taskService.create(createTaskDto);
  }
}
```

**FastAPI Router (equivalent):**
```python
router = APIRouter(prefix="/tasks")

@router.post("/", response_model=TaskResponse)
async def create_task(
    task_data: TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    return await TaskService.create_task(db, task_data)
```

### Vue 3 Composition API Basics

**Reactive State:**
```javascript
import { ref } from 'vue'

const count = ref(0)  // Like useState(0) in React
count.value++         // Update value
```

**Lifecycle Hooks:**
```javascript
import { onMounted } from 'vue'

onMounted(() => {
  // Runs when component is mounted
  // Like useEffect(() => {}, []) in React
  // Like ngOnInit() in Angular
})
```

**Props and Events:**
```javascript
// Receive data from parent
const props = defineProps({ tasks: Array })

// Send data to parent
const emit = defineEmits(['taskCreated'])
emit('taskCreated', newTask)
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks/` | Get all tasks |
| GET | `/tasks/{id}` | Get single task |
| POST | `/tasks/` | Create new task |
| PATCH | `/tasks/{id}` | Update task |
| DELETE | `/tasks/{id}` | Delete task |

### Example API Calls

**Create Task:**
```bash
curl -X POST "http://localhost:8000/tasks/" \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn FastAPI", "description": "Complete tutorial", "status": "pending"}'
```

**Get All Tasks:**
```bash
curl http://localhost:8000/tasks/
```

**Update Task:**
```bash
curl -X PATCH "http://localhost:8000/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

## Learning Resources

### FastAPI
- Official docs: https://fastapi.tiangolo.com/
- SQLAlchemy: https://docs.sqlalchemy.org/
- Pydantic: https://docs.pydantic.dev/

### Vue 3
- Official docs: https://vuejs.org/
- Composition API: https://vuejs.org/guide/extras/composition-api-faq.html
- Axios: https://axios-http.com/

## Next Steps to Learn More

1. **Add Authentication**: Implement JWT tokens (FastAPI's OAuth2 + Vue auth state)
2. **Add Validation**: More complex Pydantic validators
3. **Add Testing**: pytest for backend, Vitest for frontend
4. **Add Migrations**: Use Alembic for database migrations
5. **Add State Management**: Pinia for Vue (like Redux/Zustand)
6. **Deploy**: Docker containers for both services

## Common Issues

**CORS Error?**
- Make sure FastAPI backend is running on port 8000
- Check CORS middleware in `main.py` includes your frontend URL

**Database not created?**
- The SQLite database is created automatically on first run
- File location: `backend/tasks.db`

**Port already in use?**
- Backend: Change port in uvicorn command: `--port 8001`
- Frontend: Change port in `vite.config.js`

## License

MIT - Free to use for learning purposes
