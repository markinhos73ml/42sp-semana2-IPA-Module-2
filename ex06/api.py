from fastapi import FastAPI, HTTPException, Response, Request
from datetime import datetime
from account import Account
import sys

app = FastAPI()


@app.get("/", response_model=dict[str, str])
def get() -> None:
    return {"message": "Bem-vindo à minha API!"}


@app.post("/", status_code=201)
async def post(request: Request) -> None:
    try:
        data = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid or empty JSON body")

    if not data:
        raise HTTPException(status_code=400, detail="Empty request body")
    return Response(status_code=201)


@app.get("/info")
def get_info():
    return {
        "now": datetime.now().isoformat(sep=" ", timespec="microseconds"),
        "version": sys.version,
    }


@app.post("/create")
def create_account(account: Account):
    return Response(status_code=201)
