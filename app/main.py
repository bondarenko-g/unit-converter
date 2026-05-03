import os
from fastapi.staticfiles import StaticFiles
import uvicorn

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router as convert_router


app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(convert_router)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

def main():
    uvicorn.run("main:app", host="127.0.0.1", port=8000)

if __name__ == "__main__":
    main()
