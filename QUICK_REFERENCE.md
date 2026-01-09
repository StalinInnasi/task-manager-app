# Quick Reference: NestJS → FastAPI Mapping

For developers coming from Node.js/NestJS background.

## File Structure Comparison

### NestJS Structure
```
src/
├── main.ts                    # App entry
├── app.module.ts              # Root module
├── tasks/
│   ├── task.module.ts         # Feature module
│   ├── task.controller.ts     # Routes/endpoints
│   ├── task.service.ts        # Business logic
│   ├── task.entity.ts         # TypeORM entity
│   └── dto/
│       ├── create-task.dto.ts
│       └── update-task.dto.ts
```

### FastAPI Structure (This Project)
```
app/
├── main.py                    # App entry (main.ts + app.module.ts combined)
├── database.py                # DB config (like database.module.ts)
├── models/
│   └── task.py                # SQLAlchemy model (like task.entity.ts)
├── schemas/
│   └── task.py                # Pydantic DTOs (create-task.dto.ts)
├── services/
│   └── task_service.py        # Business logic (task.service.ts)
└── routers/
    └── tasks.py               # Routes (task.controller.ts)
```

## Code Snippets Comparison

### 1. Creating the App

**NestJS (main.ts):**
```typescript
const app = await NestFactory.create(AppModule);
app.enableCors();
await app.listen(3000);
```

**FastAPI (main.py):**
```python
app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"])
# Run with: uvicorn app.main:app --reload
```

### 2. Dependency Injection

**NestJS:**
```typescript
@Injectable()
export class TaskService {
  constructor(
    @InjectRepository(Task)
    private taskRepository: Repository<Task>,
  ) {}
}
```

**FastAPI:**
```python
# In routers/tasks.py
async def create_task(
    db: AsyncSession = Depends(get_db)  # DB injected here
):
    return await TaskService.create_task(db, task_data)
```

### 3. Routing

**NestJS:**
```typescript
@Controller('tasks')
export class TaskController {
  @Get()
  findAll() { }

  @Post()
  create(@Body() dto: CreateTaskDto) { }

  @Patch(':id')
  update(@Param('id') id: number, @Body() dto: UpdateTaskDto) { }
}
```

**FastAPI:**
```python
router = APIRouter(prefix="/tasks")

@router.get("/")
async def get_tasks(): pass

@router.post("/", response_model=TaskResponse)
async def create_task(task_data: TaskCreate): pass

@router.patch("/{task_id}")
async def update_task(task_id: int, task_data: TaskUpdate): pass
```

### 4. DTOs / Schemas

**NestJS:**
```typescript
export class CreateTaskDto {
  @IsString()
  @MinLength(1)
  title: string;

  @IsOptional()
  @IsString()
  description?: string;
}
```

**FastAPI:**
```python
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = None
```

### 5. Database Models

**NestJS (TypeORM):**
```typescript
@Entity('tasks')
export class Task {
  @PrimaryGeneratedColumn()
  id: number;

  @Column()
  title: string;

  @CreateDateColumn()
  createdAt: Date;
}
```

**FastAPI (SQLAlchemy):**
```python
class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
```

### 6. Service Layer

**NestJS:**
```typescript
@Injectable()
export class TaskService {
  async create(dto: CreateTaskDto): Promise<Task> {
    const task = this.taskRepository.create(dto);
    return this.taskRepository.save(task);
  }
}
```

**FastAPI:**
```python
class TaskService:
    @staticmethod
    async def create_task(db: AsyncSession, task_data: TaskCreate) -> Task:
        new_task = Task(**task_data.model_dump())
        db.add(new_task)
        await db.commit()
        return new_task
```

### 7. Error Handling

**NestJS:**
```typescript
if (!task) {
  throw new NotFoundException('Task not found');
}
```

**FastAPI:**
```python
if not task:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Task not found"
    )
```

## Key Differences

### 1. Decorators vs Functions
- **NestJS**: Heavy use of decorators (@Injectable, @Controller, @Get)
- **FastAPI**: Decorators only for routes, more functional style

### 2. Type System
- **NestJS**: TypeScript (compile-time types)
- **FastAPI**: Python type hints (runtime validation via Pydantic)

### 3. Dependency Injection
- **NestJS**: Constructor-based injection (class instances)
- **FastAPI**: Function parameter injection using Depends()

### 4. Modules
- **NestJS**: Explicit module system (@Module decorators)
- **FastAPI**: No modules, routers are directly included

### 5. Validation
- **NestJS**: class-validator + class-transformer
- **FastAPI**: Pydantic (automatic validation + serialization)

### 6. Async/Await
- **NestJS**: Optional (supports both sync and async)
- **FastAPI**: Recommended (use async def for I/O operations)

## Common Patterns

### Repository Pattern (NestJS) vs Service Pattern (FastAPI)

**NestJS:**
```typescript
// Inject repository
constructor(
  @InjectRepository(Task)
  private taskRepo: Repository<Task>
) {}

// Use repository
await this.taskRepo.find()
await this.taskRepo.save(task)
```

**FastAPI:**
```python
# Get database session via dependency
db: AsyncSession = Depends(get_db)

# Use SQLAlchemy directly
result = await db.execute(select(Task))
await db.commit()
```

### Guards (NestJS) vs Dependencies (FastAPI)

**NestJS:**
```typescript
@UseGuards(AuthGuard)
@Get('protected')
getProtected() { }
```

**FastAPI:**
```python
async def get_current_user(token: str = Depends(oauth2_scheme)):
    # Verify token
    return user

@router.get("/protected")
async def protected_route(user = Depends(get_current_user)):
    pass
```

## Running Commands

| Task | NestJS | FastAPI |
|------|--------|---------|
| **Install** | `npm install` | `pip install -r requirements.txt` |
| **Run dev** | `npm run start:dev` | `uvicorn app.main:app --reload` |
| **Run tests** | `npm test` | `pytest` |
| **Build** | `npm run build` | (No build, Python is interpreted) |

## Testing

**NestJS (Jest):**
```typescript
describe('TaskService', () => {
  it('should create task', async () => {
    const task = await service.create(dto);
    expect(task.id).toBeDefined();
  });
});
```

**FastAPI (pytest):**
```python
def test_create_task():
    response = client.post("/tasks/", json={"title": "Test"})
    assert response.status_code == 201
    assert response.json()["title"] == "Test"
```

## When to Use What?

### Use NestJS if:
- Your team is already strong in TypeScript
- You need enterprise-grade architecture
- You want strong typing at compile-time
- You're building a large monolithic backend

### Use FastAPI if:
- You need high performance (FastAPI is faster)
- You want simpler, more concise code
- You're doing data science/ML integration
- You need automatic API documentation

## Summary

Both frameworks follow similar principles:
- ✅ Service-based architecture
- ✅ Dependency injection
- ✅ DTO/Schema validation
- ✅ Auto-generated API docs
- ✅ Async/await support

The main difference is **implementation style**:
- NestJS = Class-based, decorator-heavy, TypeScript
- FastAPI = Function-based, Pythonic, type hints

Choose based on your team's strengths and project requirements!
