
from pathlib import Path

from fastapi import FastAPI,UploadFile,File, Request,HTTPException as FastAPIHTTPException
from fastapi.responses import JSONResponse
# from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from config.mongo import connect_to_mongo, close_mongo_connection
from config.chroma import chromadb_client
from pydantic import BaseModel
import os
import traceback
import torch.nn.functional as F
import torch
# from db.logger import logger
# from utils.index import process_etl_file,get_etl_health_check
# Optional tokenizer - only load if needed
tokenizer = None

from fastapi.staticfiles import StaticFiles

# DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "data.json"

@asynccontextmanager
async def lifespan(app: FastAPI):
    connect_to_mongo()
    chromadb_client.connect_to_chroma()  # Use index name from environment variable
    # seed_database()
    yield
    chromadb_client.close_chroma_connection()
    close_mongo_connection()

app = FastAPI(
    title="PhoenixMesh API",
    lifespan=lifespan
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    connect_to_mongo()
    chromadb_client.connect_to_chroma()  # Use index name from environment variable
    yield
    chromadb_client.close_chroma_connection()
    close_mongo_connection()