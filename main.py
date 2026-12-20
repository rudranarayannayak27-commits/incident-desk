from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def home():
        
      return {"message": "welcome to incident desk"}






























@app.get("/tickets")

def get_tickets():

  return []
