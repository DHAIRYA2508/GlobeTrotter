from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.auth import UserRegister, UserLogin, UserResponse, Token
from app.services.auth import AuthService
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(schema: UserRegister, db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.register_user(schema)

@router.post("/login", response_model=Token)
def login(schema: UserLogin, db: Session = Depends(get_db)):
    service = AuthService(db)
    auth_data = service.authenticate_user(schema)
    return {
        "access_token": auth_data["access_token"],
        "token_type": auth_data["token_type"]
    }

# Also support standard form-based login for Swagger UI compatibility
@router.post("/login/swagger", response_model=Token, include_in_schema=False)
def login_swagger(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    service = AuthService(db)
    login_schema = UserLogin(Username=form_data.username, Password=form_data.password)
    auth_data = service.authenticate_user(login_schema)
    return {
        "access_token": auth_data["access_token"],
        "token_type": auth_data["token_type"]
    }

@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user
