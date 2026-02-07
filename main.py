from fastapi import FastAPI
from database import Base, engine, create_database_if_not_exists
import auth

app = FastAPI()

# create database
create_database_if_not_exists()

# create tables
Base.metadata.create_all(bind = engine)

# endpoints
app.include_router(auth.router1, prefix='/auth', tags=['auth'])
app.include_router(auth.router2, prefix='/users', tags=['users'])