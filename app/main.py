# from fastapi import FastAPI

# app = FastAPI()
# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     return{
#         "user_id": user_id
#     }
from fastapi import FastAPI

app = FastAPI()
@app.get("/search")
def search(keyword: str,
           page: int = 1
           ):
    return{
        "keyword": keyword,
        "page": page
    }