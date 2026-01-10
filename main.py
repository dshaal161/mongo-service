from fastapi import FastAPI, Body, HTTPException
from pymongo import MongoClient
from typing import Any, Dict, List

app = FastAPI()

# Connect to local mongo
client = MongoClient("mongodb://localhost:27017/")
db = client["infra_db"]
collection = db["vms"]


@app.post("/get_records")
def get_records(query: Dict[str, Any] = Body(default={})):
    """
    Expects a JSON body with a query.
    Example: {"vm_os": "linux"}
    Returns ALL matching records.
    """
    cursor = collection.find(query)

    results = []
    for doc in cursor:
        doc['_id'] = str(doc['_id'])
        results.append(doc)

    return results


@app.post("/insert_record")
def insert_record(data: Dict[str, Any] = Body(...)):
    """
    Expects a single record in JSON format.
    Returns the new _id.
    """
    if not data:
        raise HTTPException(status_code=400, detail="No data provided")
    result = collection.insert_one(data)
    return {"_id": str(result.inserted_id)}


