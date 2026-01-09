"""
Task Router (Controller Layer)
Similar to: @Controller('tasks') in NestJS (task.controller.ts)

This handles HTTP requests and responses.
Business logic stays in the service layer.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.database import get_db
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.services.task_service import TaskService

# Create router (like @Controller('tasks') in NestJS)
# All routes here will be prefixed with /tasks
router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],  # Groups endpoints in Swagger docs
)


# CREATE: POST /tasks
# Similar to: @Post() in NestJS controller
@router.post(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_task(
    task_data: TaskCreate,  # Request body (like @Body() in NestJS)
    db: AsyncSession = Depends(get_db),  # DI (like constructor injection in NestJS)
):
    """
    Create a new task

    Lifecycle:
    1. FastAPI validates request body against TaskCreate schema
    2. get_db() dependency provides database session
    3. Service layer handles business logic
    4. Response is validated against TaskResponse schema
    5. FastAPI auto-generates JSON response

    Like NestJS:
    @Post()
    async create(@Body() createTaskDto: CreateTaskDto) {
      return this.taskService.create(createTaskDto);
    }
    """
    task = await TaskService.create_task(db, task_data)
    return task


# READ: GET /tasks (list all)
# Similar to: @Get() in NestJS
@router.get("/", response_model=List[TaskResponse])
async def get_tasks(db: AsyncSession = Depends(get_db)):
    """
    Get all tasks

    Like NestJS:
    @Get()
    async findAll() {
      return this.taskService.findAll();
    }
    """
    tasks = await TaskService.get_all_tasks(db)
    return tasks


# READ: GET /tasks/{task_id} (get one)
# Similar to: @Get(':id') in NestJS
@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: int,  # Path parameter (like @Param('id') in NestJS)
    db: AsyncSession = Depends(get_db),
):
    """
    Get a single task by ID

    Like NestJS:
    @Get(':id')
    async findOne(@Param('id') id: number) {
      return this.taskService.findOne(id);
    }
    """
    task = await TaskService.get_task_by_id(db, task_id)

    if not task:
        # HTTP 404 error (like: throw new NotFoundException() in NestJS)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )

    return task


# UPDATE: PATCH /tasks/{task_id}
# Similar to: @Patch(':id') in NestJS
@router.patch("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,  # Path parameter
    task_data: TaskUpdate,  # Request body
    db: AsyncSession = Depends(get_db),
):
    """
    Update a task (partial update)

    Like NestJS:
    @Patch(':id')
    async update(@Param('id') id: number, @Body() updateTaskDto: UpdateTaskDto) {
      return this.taskService.update(id, updateTaskDto);
    }
    """
    task = await TaskService.update_task(db, task_id, task_data)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )

    return task


# DELETE: DELETE /tasks/{task_id}
# Similar to: @Delete(':id') in NestJS
@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    db: AsyncSession = Depends(get_db),
):
    """
    Delete a task

    Like NestJS:
    @Delete(':id')
    async remove(@Param('id') id: number) {
      return this.taskService.remove(id);
    }
    """
    deleted = await TaskService.delete_task(db, task_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )

    return None  # 204 No Content
