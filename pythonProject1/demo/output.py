
# 自动生成的后端接口（由 MiMo Code Agent 生成）
from fastapi import FastAPI
app = FastAPI(title="Auto-Generated API")

@app.get("/")
def home():
    return {"message": "Hello from MiMo Code Agent"}

@app.get("/user/{id}")
def get_user(id: int):
    return {"id": id, "name": "Auto Generated User"}
