"""
Database Model (ORM Entity)
Similar to: TypeORM Entity in NestJS (task.entity.ts)
"""

from sqlalchemy import Column, Integer, String, DateTime, func
from app.database import Base


class Task(Base):
    """
    SQLAlchemy Model - represents the 'tasks' table
    Like: @Entity() class in NestJS with TypeORM
    """
    __tablename__ = "tasks"  # Table name in database

    # Similar to: @PrimaryGeneratedColumn() in TypeORM
    id = Column(Integer, primary_key=True, index=True)

    # Similar to: @Column() in TypeORM
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)

    # Status: 'pending' or 'completed'
    status = Column(String, default="pending", nullable=False)

    # Auto-generated timestamps (like @CreateDateColumn in TypeORM)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
