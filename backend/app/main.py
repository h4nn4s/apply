from fastapi import FastAPI

app = FastAPI(title="Apply API")


@app.get("/")
def read_root():
    return {"message": "Welcome to Apply API"}