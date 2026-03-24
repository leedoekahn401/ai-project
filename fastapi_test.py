from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def getRoot():
    return {"Hi":"Nice one"}

@app.get("/item/{item_id}")
def getItem():
    return {"item_id": item_id, "Hi":"holl"}
