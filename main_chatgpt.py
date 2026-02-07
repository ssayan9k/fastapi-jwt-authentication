# ============================================
# SIMPLE JWT AUTH - SINGLE FILE VERSION
# ============================================

from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta
import secrets

app = FastAPI()

# ============================================
# FAKE DATABASE (Dictionary instead of MySQL)
# ============================================

fake_db = {}

# ============================================
# SECURITY CONFIGURATION
# ============================================

SECRET_KEY = secrets.token_hex(32)   # auto-generated when server starts
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")
security = HTTPBearer()

# ============================================
# SECURITY UTILITIES (LIKE YOUR PROJECT)
# ============================================

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def create_access_token(data: dict):
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = data.copy()
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# ============================================
# REGISTER
# ============================================

@app.post("/register")
def register(email: str, password: str, role: str = "user"):

    if email in fake_db:
        raise HTTPException(status_code=400, detail="Email already exists")

    fake_db[email] = {
        "email": email,
        "password": hash_password(password),
        "role": role,
        "id": len(fake_db) + 1
    }

    return {"message": "User registered successfully"}

# ============================================
# LOGIN
# ============================================

@app.post("/login")
def login(email: str, password: str):

    db_user = fake_db.get(email)

    if not db_user or not verify_password(password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "user_id": db_user["id"],
        "role": db_user["role"]
    })

    return {"access_token": token, "token_type": "bearer"}

# ============================================
# PROTECTED ROUTE
# ============================================

@app.get("/profile")
def profile(credentials: HTTPAuthorizationCredentials = Depends(security)):

    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return {
            "user_id": payload.get("user_id"),
            "role": payload.get("role"),
            "message": "Access granted"
        }
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")