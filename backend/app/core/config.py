from dotenv import load_dotenv
import os

load_dotenv()

APP_NAME=os.getenv("APP_NAME")
VERSION=os.getenv("VERSION")

HOST=os.getenv("HOST")
PORT=os.getenv("PORT")

DEBUG=os.getenv("DEBUG") 

DATABASE_URL = os.getenv("DATABASE_URL")