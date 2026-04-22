from fastapi import fastapi
app=fastapi()
@app.get("/")
def home():
    return{"message":"API chal rahi hain"}

@app.get("/add")
def add(a:float, b:float):
    return{"return":a+b}

@app.get("/sub")
def sub(a:float, b:float):
    return{"return":a-b}

@app.get("/mul")
def mul(a:float, b:float):
    return{"return":a*b}

@app.get("/div")
def div(a:float, b:float):
    if b==0:
        return{"error":"cannot divide by zero"}
    return{"return":a/b}