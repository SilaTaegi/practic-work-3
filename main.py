import json
from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI()
DATA_FILE = "data.json"

def load():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.get("/items")
def get_items(sorting: Optional[str] = None):
    data = load()
    if sorting == "asc":
        data.sort(key=lambda x: x.get("name", ""))
    elif sorting == "desc":
        data.sort(key=lambda x: x.get("name", ""), reverse=True)
    return data

@app.post("/items")
def create_item(item: dict):
    data = load()
    item["id"] = max([i.get("id", 0) for i in data], default=0) + 1
    data.append(item)
    save(data)
    return item

@app.put("/items/{item_id}")
def update_item(item_id: int, item: dict):
    data = load()
    for i, existing in enumerate(data):
        if existing.get("id") == item_id:
            item["id"] = item_id
            data[i] = item
            save(data)
            return item
    raise HTTPException(404, "Item not found")

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    data = load()
    new_data = [i for i in data if i.get("id") != item_id]
    if len(new_data) == len(data):
        raise HTTPException(404, "Item not found")
    save(new_data)
    return {"message": "deleted"}