# API Call Project

A small Python program that calls a free public API (JSONPlaceholder) and prints selected fields.

## Setup

1. Install Python 3
2. `git clone https://github.com/sdshakilabegam/python-foundations.git`
3. `cd python-foundations/api_project`
4. `python3 -m venv venv`
5. `source venv/bin/activate`
6. `pip install -r requirements.txt`
7. `python api_call.py`

## Sample output

```
Status code: 200
Name: Leanne Graham
Username: Bret
Email: Sincere@april.biz
City: Gwenborough
Company: Romaguera-Crona
```

## Error handling

- No internet: `Error: No internet connection.`
- Wrong URL: `Error: Bad response from the server: 404 ...`
