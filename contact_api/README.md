# Contact Book API

A small FastAPI app with 2 GET endpoints that return the Contact Book data (contacts.json from the contact_book folder).

## Setup

1. `cd python-foundations/contact_api`
2. `python3 -m venv venv`
3. `source venv/bin/activate`
4. `pip install -r requirements.txt`
5. `uvicorn main:app --reload`
6. Open http://127.0.0.1:8000/docs

## Endpoints

- GET /contacts : all contacts and the total count
- GET /contacts/{name} : one contact by name (not case sensitive), 404 if not found
