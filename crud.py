from fastapi  import APIRouter, Depends, HTTPException
from pydantic import BaseModel

router = APIRouter()

class ToDo(BaseModel):
    id : int
    name : str
    description : str
    done: bool
todos = []    
     

@router.get('/')
def Show_Todos():
    return todos 

@router.post('/')
def create_todo(todo: ToDo):
    todos.append(todo)
    return{"message":"Todo created successfully"}

@router.put('/{todo_id}')
def update_todo(todo_id: int, updated_todo: ToDo):
    for i, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[i] = updated_todo
            return {"message": "your Todo Has been created"}

    return {"message":"update failed"}

@router.delete('/{todo_id}')
def delete_todo(todo_id: int):
    global todos
    todos = [todo for todo in todos if todo.id != todo_id]
    return {"message": "todo dekleted"}
