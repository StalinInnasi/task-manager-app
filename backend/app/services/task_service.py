"""
Task Service (Business Logic Layer)
Similar to: @Injectable() service in NestJS (task.service.ts)

This is where you put your business logic, separate from HTTP concerns.
In NestJS, you'd have a TaskService class with @Injectable().
"""

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from typing import List, Optional


class TaskService:
    """
    Service class containing business logic for tasks.
    Like: TaskService in NestJS with @Injectable() decorator

    In NestJS, this would be:
    @Injectable()
    export class TaskService {
      constructor(
        @InjectRepository(Task)
        private taskRepository: Repository<Task>
      ) {}
    }
    """

    @staticmethod
    async def create_task(db: AsyncSession, task_data: TaskCreate) -> Task:
        """
        Create a new task
        Similar to: async create(createTaskDto: CreateTaskDto) in NestJS
        """
        # Create new task instance (like: this.taskRepository.create(dto))
        new_task = Task(
            title=task_data.title,
            description=task_data.description,
            status=task_data.status or "pending",
        )

        # Add to session and commit (like: this.taskRepository.save(task))
        db.add(new_task)
        await db.commit()
        await db.refresh(new_task)  # Get the saved instance with ID

        return new_task

    @staticmethod
    async def get_all_tasks(db: AsyncSession) -> List[Task]:
        """
        Get all tasks
        Similar to: async findAll() in NestJS
        Like: this.taskRepository.find()
        """
        result = await db.execute(select(Task).order_by(Task.created_at.desc()))
        tasks = result.scalars().all()
        return tasks

    @staticmethod
    async def get_task_by_id(db: AsyncSession, task_id: int) -> Optional[Task]:
        """
        Get a single task by ID
        Similar to: async findOne(id: number) in NestJS
        Like: this.taskRepository.findOne({ where: { id } })
        """
        result = await db.execute(select(Task).where(Task.id == task_id))
        task = result.scalar_one_or_none()
        return task

    @staticmethod
    async def update_task(
        db: AsyncSession, task_id: int, task_data: TaskUpdate
    ) -> Optional[Task]:
        """
        Update a task
        Similar to: async update(id: number, updateTaskDto: UpdateTaskDto) in NestJS
        """
        # Find the task
        task = await TaskService.get_task_by_id(db, task_id)

        if not task:
            return None

        # Update only provided fields (partial update)
        update_data = task_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(task, key, value)

        await db.commit()
        await db.refresh(task)

        return task

    @staticmethod
    async def delete_task(db: AsyncSession, task_id: int) -> bool:
        """
        Delete a task
        Similar to: async remove(id: number) in NestJS
        Like: this.taskRepository.delete(id)
        """
        task = await TaskService.get_task_by_id(db, task_id)

        if not task:
            return False

        await db.delete(task)
        await db.commit()

        return True
