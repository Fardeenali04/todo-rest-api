from fastapi import FastAPI

app = FastAPI()

# In-memory storage (list of tasks)
todos = []
id_counter = 1


@app.get("/")
def root():
    return {"message": "Todo API is running"}


@app.get("/todos")
def get_todos():
    return todos


@app.post("/todos")
def create_todo(title: str):
    global id_counter
    todo = {"id": id_counter, "title": title, "done": False}
    todos.append(todo)
    id_counter += 1
    return todo


@app.put("/todos/{todo_id}")
def mark_done(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            return todo
    return {"error": "Todo not found"}


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    global todos
    todos = [t for t in todos if t["id"] != todo_id]
    return {"message": "Deleted successfully"}