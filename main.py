from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def getRoot():
    return {"Hi":"Nice one"}

@app.get("/item/{item_id}")
async def getItem(item_id: int, q: str | None = None):
    return {"item_id": item_id, "query": q}
