# snippet-manager

Tag-based code snippet manager

## Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Deps:** fastapi, uvicorn, sqlalchemy, aiosqlite, pydantic, pygments

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm start
```

## Docker

```bash
docker build -t snippet-manager .
docker run -p 8000:8000 snippet-manager
```
