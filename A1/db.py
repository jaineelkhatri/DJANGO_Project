from functools import lru_cache
from django.conf import settings
from pymongo import MongoClient


@lru_cache(maxsize=1)
def get_client():
    """Return a cached MongoClient configured from Django settings (.env)."""
    return MongoClient(settings.MONGO_URI, serverSelectionTimeoutMS=5000)


def get_db():
    """Return the configured MongoDB database."""
    return get_client()[settings.MONGO_DB_NAME]


def get_students_collection():
    """Return the MongoDB collection used for student registrations."""
    return get_db()[settings.MONGO_COLLECTION_NAME]
