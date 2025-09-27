import os
from typing import Optional

import weaviate
from weaviate.auth import AuthApiKey
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()


_client: Optional[weaviate.Client] = None


def _build_client() -> Optional[weaviate.Client]:
    url = os.getenv("WEAVIATE_URL")
    api_key = os.getenv("WEAVIATE_API_KEY")
    if not url:
        return None
    auth = AuthApiKey(api_key) if api_key else None
    return weaviate.Client(url=url, auth_client_secret=auth)


def weav_client() -> Optional[weaviate.Client]:
    global _client
    if _client is None:
        try:
            _client = _build_client()
        except Exception:
            _client = None
    return _client


def ensure_schema():
    client = weav_client()
    if client is None:
        return
    schema = client.schema.get()
    class_names = {c.get("class") for c in schema.get("classes", [])}
    if "AirportDoc" in class_names:
        return
    client.schema.create_class({
        "class": "AirportDoc",
        "vectorizer": "none",
        "properties": [
            {"name": "type", "dataType": ["text"]},
            {"name": "id", "dataType": ["text"]},
            {"name": "flight_number", "dataType": ["text"]},
            {"name": "origin", "dataType": ["text"]},
            {"name": "destination", "dataType": ["text"]},
            {"name": "departure_time", "dataType": ["text"]},
            {"name": "arrival_time", "dataType": ["text"]},
            {"name": "status", "dataType": ["text"]},
            {"name": "first_name", "dataType": ["text"]},
            {"name": "last_name", "dataType": ["text"]},
            {"name": "email", "dataType": ["text"]},
            {"name": "flight_id", "dataType": ["text"]},
            {"name": "text", "dataType": ["text"]},
        ],
    })


def upsert_document(class_name: str, uuid_str: str, obj: dict):
    client = weav_client()
    if client is None:
        return
    try:
        vector = None
        try:
            api_key = os.getenv("OPENAI_API_KEY")
            if api_key and obj.get("text"):
                embeddings = OpenAIEmbeddings(openai_api_key=api_key)
                vector = embeddings.embed_query(obj["text"])  # 1D list
        except Exception:
            vector = None

        client.data_object.create(data_object=obj, class_name=class_name, uuid=uuid_str, vector=vector)
    except weaviate.exceptions.UnexpectedStatusCodeException:
        client.data_object.replace(data_object=obj, class_name=class_name, uuid=uuid_str)


def delete_document(class_name: str, uuid_str: str):
    client = weav_client()
    if client is None:
        return
    try:
        client.data_object.delete(class_name=class_name, uuid=uuid_str)
    except weaviate.exceptions.UnexpectedStatusCodeException:
        pass


