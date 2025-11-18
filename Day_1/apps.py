from fastapi import FastAPI
import uvicorn

apps=FastAPI()

@apps.get("/add")
def addition(a,b):
    return float(a) + float(b)

@apps.get("/subtract")
def subtraction(a,b):
    return float(a) - float(b)

if __name__ == "__main__":
    uvicorn.run(apps, host="0.0.0.0", port=9321)