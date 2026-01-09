"""
Main FastAPI Application
Similar to: main.ts + app.module.ts in NestJS

This is the entry point of your application.
It creates the FastAPI app, registers routers, and configures middleware.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.database import engine, Base
from app.routers import tasks


# Lifespan events (startup/shutdown)
# Similar to: onModuleInit() and onModuleDestroy() in NestJS
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Runs on application startup and shutdown
    Like: NestJS lifecycle hooks
    """
    # Startup: Create database tables
    print("Creating database tables...")
    async with engine.begin() as conn:
        # Create all tables (in production, use migrations like Alembic)
        await conn.run_sync(Base.metadata.create_all)
    print("Database initialized!")

    yield  # Application runs here

    # Shutdown: cleanup if needed
    print("Shutting down...")


# Create FastAPI app instance
# Similar to: creating NestFactory in main.ts
# Like: const app = await NestFactory.create(AppModule)
app = FastAPI(
    title="Task Manager API",
    description="A simple task management API built with FastAPI",
    version="1.0.0",
    lifespan=lifespan,
)


# CORS Middleware (Cross-Origin Resource Sharing)
# Similar to: app.enableCors() in NestJS
# Allows your Vue frontend to call this API from a different port
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vue dev server (Vite default port)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, PATCH, DELETE, etc.)
    allow_headers=["*"],  # Allows all headers
)


# Register routers (controllers)
# Similar to: importing modules in AppModule's imports array in NestJS
# Like: @Module({ imports: [TaskModule] })
app.include_router(tasks.router)


# Root endpoint
@app.get("/")
async def root():
    """
    Health check endpoint
    Similar to: a simple @Get() in AppController
    """
    return {
        "message": "Task Manager API",
        "docs": "/docs",
        "version": "1.0.0",
    }


"""
REQUEST LIFECYCLE EXPLANATION (FastAPI vs NestJS):

FastAPI:
1. Request comes in (e.g., POST /tasks)
2. Router matches the route (@router.post in tasks.py)
3. Dependencies are resolved (get_db() provides database session)
4. Request body is validated against Pydantic schema (TaskCreate)
5. Route handler calls service layer (TaskService.create_task)
6. Service interacts with database (SQLAlchemy)
7. Response is validated against response schema (TaskResponse)
8. FastAPI serializes to JSON and returns HTTP response

NestJS (for comparison):
1. Request comes in (e.g., POST /tasks)
2. Middleware runs (if any)
3. Guards check authorization (if any)
4. Interceptors (before) run (if any)
5. Pipes validate and transform @Body() (like DTOs with class-validator)
6. Controller method executes (@Post() in TaskController)
7. Service method is called (TaskService.create())
8. TypeORM interacts with database
9. Interceptors (after) run (if any)
10. Response is returned

Key differences:
- FastAPI uses Pydantic for validation (vs class-validator in NestJS)
- FastAPI uses dependency injection via Depends() (vs constructor injection)
- FastAPI is more functional, NestJS is more class-based
- Both support async/await natively
- Both auto-generate OpenAPI/Swagger docs
"""
