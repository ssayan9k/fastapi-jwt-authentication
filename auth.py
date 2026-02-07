# ============================================
# AUTHENTICATION ROUTES (Register + Login + JWT)
# ============================================
from sqlalchemy.orm import Session
from database import get_db
import models
from fastapi import APIRouter, Depends, HTTPException

from passlib.context import CryptContext
import schema

from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from typing import Annotated
from datetime import datetime, timedelta

from jose import jwt

# Secret key used to sign the JWT token
SECRET_KEY = '356e5b051f263be117f1fe96f8b202591ca576f114472688f133a5b52d8779e8'

# Algorithm used to encode JWT
ALGORITHM = 'HS256'

# Token expiration time (in minutes)
ACCESS_TOKEN_EXPIRE_MINUTES = 30



# password hashing and verification manager -> CryptContext Using Argon2
pwd_context = CryptContext(schemes=['argon2'])


# router initilization
router1 = APIRouter()
router2 = APIRouter()

# ============================================
# 1. REGISTER ENDPOINT
# ============================================

@router1.post('/register')
def create_user(user:schema.CreateUserRequest, db:Session=Depends(get_db)):
    """
    - Hash the password before storing.
    - Save user in database.
    """

    # Create new user object
    new_user = models.Users(
        username = user.username,
        hashed_password = pwd_context.hash(user.password)
        )
    

    # Save to database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user



# ============================================
# 2. LOGIN ENDPOINT
# ============================================

@router1.post('/login')
def login_user(form_data : Annotated[OAuth2PasswordRequestForm, Depends()], db:Session=Depends(get_db)):
    """
    Authenticate user and return JWT access token.
    """

    # Verify username and password
    user = authenticate_user(form_data.username, form_data.password, db)

    if not user:
        raise HTTPException(status_code=401, detail='Invalid Username or password')
    
    # Create JWT token with username as subject
    access_token = create_access_token({'sub':user.username})

    return {
        "access_token": access_token,
        'token_type':'bearer'
    }

# ------------------------------
#  USER AUTHENTICATION FUNCTION 
# ------------------------------
def authenticate_user(username:str, password:str, db:Session):
    """
    1. User exists
    2. Password matches (hashed comparison)
    """

    # Fetch user from database
    user = db.query(models.Users).filter(models.Users.username == username).first()

    if not user:
        return False
    
    # Verify hashed password
    if not pwd_context.verify(password, user.hashed_password):
        return False

    return user

# ------------------------------
#  CREATE ACCESS TOKEN 
# ------------------------------

def create_access_token(data: dict):
    """
    Create JWT token with expiration time.
    """

    # Copy data to avoid mutation
    to_encode = data.copy()

    # Set expiration time
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    # Add expiration to payload
    to_encode.update({'exp':expire})

    # Encode and return JWT token
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)




# ============================================
# 3. TOKEN AUTHENTICATION
# ============================================
router2 = APIRouter()

# Defines where the token should be obtained from
oath_2_bearer = OAuth2PasswordBearer(tokenUrl='/auth/login')


def get_current_user(token:Annotated[str, Depends(oath_2_bearer)]):
    """
    Decode JWT token and extract current user.
    Used to protect routes.
    """

    # Decode token
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    username = payload.get('sub')

    if username is None:
        raise HTTPException(status_code= 401, detail='Could not Validate Usr')
    
    return {
        'username':username
    }



@router2.get('/protected_endpoints')
def user(user:dict = Depends(get_current_user), db:Session=Depends(get_db)):
    """
    Protected route. [Requires valid JWT token.]
    Automatically calls get_current_user()
    Returns currently authenticated user.
    """
    if user is None:
        raise HTTPException(status_code=401, detail='Authentication Failed')
    return {
        'user':user
    }


