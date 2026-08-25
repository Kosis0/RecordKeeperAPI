from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import List

import models, schemas, security
from database import engine, get_db

# Create SQLite database tables automatically on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Cloud Record Keeping API",
    description="A secure REST API with JWT Authentication and CRUD operations for records.",
    version="1.0.0"
)

# ----------------- ROOT & HEALTH CHECK -----------------
@app.get("/")
def root():
    return {
        "message": "Welcome to the Record Keeping API!",
        "docs_url": "/docs",
        "status": "online"
    }

# ----------------- AUTHENTICATION ENDPOINTS -----------------
@app.post("/api/auth/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED, tags=["Authentication"])
def register(user_data: schemas.UserCreate, db: Session = Depends(get_db)):
    """Register a new user account."""
    existing_user = db.query(models.User).filter(models.User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="An account with this email already exists"
        )
    
    hashed = security.hash_password(user_data.password)
    new_user = models.User(email=user_data.email, hashed_password=hashed)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.post("/api/auth/login", response_model=schemas.Token, tags=["Authentication"])
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Login with username (email) and password to get a JWT bearer token."""
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    token = security.create_access_token(data={"sub": user.email, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}


# ----------------- RECORD KEEPING CRUD (PROTECTED) -----------------
@app.post("/api/records", response_model=schemas.RecordResponse, status_code=status.HTTP_201_CREATED, tags=["Records"])
def create_record(
    record_data: schemas.RecordCreate,
    current_user: models.User = Depends(security.get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new record belonging to the authenticated user."""
    new_record = models.Record(
        title=record_data.title,
        category=record_data.category,
        description=record_data.description,
        amount=record_data.amount,
        owner_id=current_user.id
    )
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record


@app.get("/api/records", response_model=List[schemas.RecordResponse], tags=["Records"])
def get_all_my_records(
    current_user: models.User = Depends(security.get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve all records created by the logged-in user."""
    return db.query(models.Record).filter(models.Record.owner_id == current_user.id).all()


@app.get("/api/records/{record_id}", response_model=schemas.RecordResponse, tags=["Records"])
def get_record_by_id(
    record_id: int,
    current_user: models.User = Depends(security.get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve a single record by its ID."""
    record = db.query(models.Record).filter(
        models.Record.id == record_id,
        models.Record.owner_id == current_user.id
    ).first()

    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")
    return record


@app.put("/api/records/{record_id}", response_model=schemas.RecordResponse, tags=["Records"])
def update_record(
    record_id: int,
    update_data: schemas.RecordUpdate,
    current_user: models.User = Depends(security.get_current_user),
    db: Session = Depends(get_db)
):
    """Update fields on an existing record."""
    record = db.query(models.Record).filter(
        models.Record.id == record_id,
        models.Record.owner_id == current_user.id
    ).first()

    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")

    if update_data.title is not None:
        record.title = update_data.title
    if update_data.category is not None:
        record.category = update_data.category
    if update_data.description is not None:
        record.description = update_data.description
    if update_data.amount is not None:
        record.amount = update_data.amount

    db.commit()
    db.refresh(record)
    return record


@app.delete("/api/records/{record_id}", status_code=status.HTTP_200_OK, tags=["Records"])
def delete_record(
    record_id: int,
    current_user: models.User = Depends(security.get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a record."""
    record = db.query(models.Record).filter(
        models.Record.id == record_id,
        models.Record.owner_id == current_user.id
    ).first()

    if not record:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Record not found")

    db.delete(record)
    db.commit()
    return {"message": f"Record {record_id} successfully deleted"}
