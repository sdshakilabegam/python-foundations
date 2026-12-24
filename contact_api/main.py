import json
from pathlib import Path

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Contact Book API")

FILE_PATH = Path(__file__).parent.parent / "contact_book" / "contacts.json"


def load_contacts():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}


@app.get("/contacts")
def get_all_contacts():
    contacts = load_contacts()
    return {"total": len(contacts), "contacts": contacts}


@app.get("/contacts/{name}")
def get_contact(name: str):
    contacts = load_contacts()
    for stored_name in contacts:
        if stored_name.lower() == name.lower():
            return {"name": stored_name, "details": contacts[stored_name]}
    raise HTTPException(status_code=404, detail="Contact not found")