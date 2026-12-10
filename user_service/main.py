from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("user_service")

app = FastAPI(title="User Service") 

class User(BaseModel):
    name : str 
    email : str 
    
users = {}
next_id = 1

@app.get("/")
def home():
    logger.info("User Service health endpoint accessed")
    return {"message" : "User Service is Running"} 

@app.post("/users" , status_code=201)
def create_user(user : User):
    global next_id 
    
    if any(exist["email"] == user.email for exist in users.items()):
        
        logger.warning("User creation rejected: duplicate email")

        raise HTTPException(
            status_code=409,
            detail="User with this email already exist"
        )
    
        

        
    new_user = {
        "id" : next_id,
        "name" : user.name,
        "email" : user.email
    }
    
    users[next_id] = new_user
    
    logger.info("User created successfully: ID %s", next_id)

    next_id += 1
    
    return new_user

@app.get("/users",response_model=list[User])
def get_users():
    logger.info("Request received to retrieve all users")
    return list(users.values())

@app.get("/users/{user_id}")
def get_user(user_id: int):
    logger.info("Request received to retrieve user ID %s", user_id)

    user = users.get(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    logger.info("User retrieved successfully: ID %s", user_id)

    return user
        