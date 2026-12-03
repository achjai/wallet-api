from fastapi import FastAPI

app=FastAPI()


@app.get("/health")
def check():
    return {"status":"ok"}

@app.get("/home/{user}")
def home(user : str):
    return {"Welcome home":f"{user}"}