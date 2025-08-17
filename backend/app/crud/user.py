from sqlalchemy.orm import Session
from passlib.context import CryptContext
from ..models.user import User

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, email: str, password: str, full_name: str = None, role: str = "client"):
    hashed = pwd_context.hash(password)
    user = User(email=email, hashed_password=hashed, full_name=full_name, role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)