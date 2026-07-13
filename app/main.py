from fastapi import FastAPI,Depends
from app.depend import get_school,get_user

app = FastAPI()
# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     return{
#         "user_id": user_id
#     }

# 
# @app.get("/school")
# def schools(school=Depends(get_school)):
#     return schoolfrom fastapi import FastAPI,Depends

app = FastAPI()

@app.get("/user")
def users(user=Depends(get_user)):
    return user
