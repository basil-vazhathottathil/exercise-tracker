from fastapi import FastAPI 

app = FastAPI()

@app.get("/")
def read_root():
    return {"this is the exercise tracker backend"}
