from sqlmodel import Session, select
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer

from ..models.user import User
from ..models.task import Task
from ..models.task_collaborator import TaskCollaborator
from ..config import settings

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT configuration from settings
SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

security = HTTPBearer()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against its hash.

    Args:
        plain_password: Plain text password to verify
        hashed_password: Hashed password to compare against

    Returns:
        True if passwords match, False otherwise
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Generate a hash for the given password.

    Args:
        password: Plain text password to hash

    Returns:
        Hashed password string
    """
    return pwd_context.hash(password)


def authenticate_user(session: Session, email: str, password: str) -> Optional[User]:
    """
    Authenticate a user by email and password.

    Args:
        session: Database session
        email: User's email
        password: User's plain text password

    Returns:
        User object if authentication successful, None otherwise
    """
    statement = select(User).where(User.email == email)
    user = session.exec(statement).first()
    if not user or not verify_password(password, user.password_hash):
        return None
    return user


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create a JWT access token.

    Args:
        data: Data to encode in the token
        expires_delta: Optional expiration time delta

    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)

    to_encode.update({"exp": expire})

    # Add additional security claims
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def get_current_user(token: str = Depends(security)) -> dict:
    """
    Get the current user from the JWT token.

    Args:
        token: HTTP Bearer token from request headers

    Returns:
        Dictionary containing user information from token payload

    Raises:
        HTTPException: If token is invalid or expired
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        user_id: int = payload.get("user_id")

        if email is None or user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # Additional validation can be done here
    return {"email": email, "user_id": user_id}


def get_current_user_id(token: str = Depends(security)) -> int:
    """
    Get the current user ID from the JWT token.

    Args:
        token: HTTP Bearer token from request headers

    Returns:
        User ID as integer

    Raises:
        HTTPException: If token is invalid or user ID not found
    """
    user_data = get_current_user(token)
    return user_data.get("user_id")


def verify_user_owns_task(session: Session, user_id: int, task_id: int) -> bool:
    """
    Verify that the given user owns the specified task.

    Args:
        session: Database session
        user_id: ID of the user to verify
        task_id: ID of the task to check ownership for

    Returns:
        True if user owns the task, False otherwise
    """
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = session.exec(statement).first()
    return task is not None


def verify_user_can_access_task(session: Session, user_id: int, task_id: int) -> bool:
    """
    Verify that the given user can access the specified task.
    This includes both task owners and collaborators with appropriate permissions.

    Args:
        session: Database session
        user_id: ID of the user to verify
        task_id: ID of the task to check access for

    Returns:
        True if user can access task, False otherwise
    """
    # First check if the user is the task owner
    if verify_user_owns_task(session, user_id, task_id):
        return True

    # Then check if the user is a collaborator on this task
    statement = select(TaskCollaborator).where(
        TaskCollaborator.task_id == task_id,
        TaskCollaborator.user_id == user_id
    )
    collaboration = session.exec(statement).first()

    # If a collaboration exists, the user can access the task
    return collaboration is not None


def verify_user_can_modify_task(session: Session, user_id: int, task_id: int) -> bool:
    """
    Verify that the given user can modify the specified task.
    This includes task owners and collaborators with editor or admin roles.

    Args:
        session: Database session
        user_id: ID of the user to verify
        task_id: ID of the task to check modification rights for

    Returns:
        True if user can modify task, False otherwise
    """
    # First check if the user is the task owner
    if verify_user_owns_task(session, user_id, task_id):
        return True

    # Then check if the user is a collaborator with appropriate permissions
    statement = select(TaskCollaborator).where(
        TaskCollaborator.task_id == task_id,
        TaskCollaborator.user_id == user_id
    )
    collaboration = session.exec(statement).first()

    # If collaboration exists and role allows modification (editor or admin)
    if collaboration:
        return collaboration.role in ["editor", "admin"]

    return False


def verify_user_can_view_task(session: Session, user_id: int, task_id: int) -> bool:
    """
    Verify that the given user can view the specified task.
    This includes task owners and collaborators with any role (viewer, editor, admin).

    Args:
        session: Database session
        user_id: ID of the user to verify
        task_id: ID of the task to check view rights for

    Returns:
        True if user can view task, False otherwise
    """
    return verify_user_can_access_task(session, user_id, task_id)


def verify_user_exists(session: Session, user_id: int) -> bool:
    """
    Verify that a user exists in the database.

    Args:
        session: Database session
        user_id: ID of the user to verify

    Returns:
        True if user exists, False otherwise
    """
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).first()
    return user is not None