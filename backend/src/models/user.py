from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List


class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)


class User(UserBase, table=True):
    """
    Represents a registered user of the system with authentication credentials.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    tasks: List["Task"] = Relationship(back_populates="user", cascade_delete=True)
    task_collaborations: List["TaskCollaborator"] = Relationship(back_populates="user")