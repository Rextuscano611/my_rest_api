from fastapi  import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ToDo(BaseModel):
    id : int
    name : str
    description : str

todos = []    
     

@app.get('/')
def Show_Todos():
    return todos 

@app.post('/')
def create_todo(todo: ToDo):
    todos.append(todo)
    return{"message":"Todo created successfully"}

@app.put('/{todo_id}')
def update_todo(todo_id: int, updated_todo = ToDo):
    for i, todos in enumerate(todos):
        if todos.id == todo_id:
            todos[i] = updated_todo
            return {"message": "your Todo Has been created"}

    return {"message":"failed to update"}