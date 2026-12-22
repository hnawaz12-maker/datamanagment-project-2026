"""Connections to MongoDB (raw zone) and MySQL (clean zone)."""
import os

from pymongo import MongoClient
from sqlalchemy import create_engine


def mongo_db():
    host = os.getenv("MONGO_HOST", "localhost")
    user = os.getenv("MONGO_USER", "weather")
    pwd = os.getenv("MONGO_PASSWORD", "change_me")
    name = os.getenv("MONGO_DB", "weather_raw")
    client = MongoClient(f"mongodb://{user}:{pwd}@{host}:27017/?authSource=admin")
    return client[name]


def mysql_engine():
    host = os.getenv("MYSQL_HOST", "localhost")
    user = os.getenv("MYSQL_USER", "weather")
    pwd = os.getenv("MYSQL_PASSWORD", "change_me")
    name = os.getenv("MYSQL_DATABASE", "weather_dw")
    return create_engine(f"mysql+pymysql://{user}:{pwd}@{host}:3306/{name}?charset=utf8mb4")
