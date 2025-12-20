from fastapi import FastAPI # pyright: ignore[reportMissingImports]
from dotenv import load_dotenv # pyright: ignore[reportMissingImports]
from routes import data , base

load_dotenv(".env")

app = FastAPI()

app.include_router(base.base_router)
app.include_router(data.data_router)