from fastapi import *

app=FastAPI(
    title="This is Title ",
    summary="this is summary"
)

@app.get("/")
def home():
    return {
        "info":"this is home endpoint"
    }

@app.get("/help/{place}")
def help_place(place:str):
    return{
        "help needed place":place
    }

@app.post("/sos")
def sos(message:dict):
    return{
        "message":message["emergency"]
    }