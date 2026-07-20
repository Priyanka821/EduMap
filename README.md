# EDUMap – AI-Powered Educational Roadmap Builder

Full-stack app: **Streamlit** frontend + **FastAPI** backend + **MongoDB** + **Gemini 2.5 Flash** (via LangChain).

## Project structure

```
EDUMap/
├── backend/
│   ├── main.py              # FastAPI app entrypoint
│   ├── config.py            # env-based settings
│   ├── database.py          # MongoDB connection
│   ├── models.py            # Pydantic schemas
│   ├── auth.py               # password hashing + JWT
│   ├── routes_auth.py        # /auth/register, /auth/login
│   ├── routes_profile.py     # /profile
│   ├── routes_roadmap.py     # /roadmap
│   ├── routes_chatbot.py     # /chatbot
│   ├── routes_files.py       # /files
│   ├── gemini_service.py     # LangChain + Gemini prompt logic
│   ├── file_processor.py     # PDF/DOCX/TXT/CSV/Excel text extraction
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── app.py                # Streamlit UI (login, dashboard, profile, roadmap, files, chatbot)
    ├── api_client.py         # requests wrapper around backend API
    ├── requirements.txt
    └── .env.example
```

## 1. Prerequisites

- Python 3.10+
- A MongoDB instance (local `mongod`, Docker, or MongoDB Atlas)
- A Google Gemini API key (https://aistudio.google.com/apikey)

## 2. Backend setup

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# then edit .env and set MONGO_URI, JWT_SECRET_KEY, GOOGLE_API_KEY

uvicorn main:app --reload --port 8000
```

Visit `http://localhost:8000/docs` for interactive Swagger API docs, and
`http://localhost:8000/health` to confirm MongoDB connectivity.

## 3. Frontend setup

In a second terminal:

```bash
cd frontend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# set BACKEND_URL=http://localhost:8000 (or your deployed backend URL)

streamlit run app.py
```

The app opens at `http://localhost:8501`.

## 4. Using the app

1. **Register** a new account, then **log in**.
2. Fill out your **Profile** (education level, interests, goals, skills).
3. Go to **Roadmap** and click "Generate roadmap" — Gemini produces a
   personalized, phased educational roadmap based on your profile.
4. Upload files under **Documents** (PDF/DOCX/TXT/CSV/Excel) — text is
   extracted and stored so the chatbot can reference it.
5. Use the **ChatBot** to ask educational/career questions. It answers using
   your profile, your generated roadmap, your most recently uploaded
   document, and the ongoing conversation history (memory).

## 5. Deployment notes (Phase 7)

- **Backend**: Deploy to Render (or Railway/Fly.io) as a standard FastAPI
  service. Set `MONGO_URI`, `JWT_SECRET_KEY`, `GOOGLE_API_KEY`, and
  `ALLOWED_ORIGINS` (your deployed Streamlit URL) as environment variables
  in the host's dashboard — do not commit `.env`.
- **Frontend**: Deploy to Streamlit Community Cloud (or Render). Set
  `BACKEND_URL` to your deployed backend's public URL as a secret/env var.
- **MongoDB**: Use MongoDB Atlas for a managed, internet-reachable database;
  whitelist your backend host's IP (or `0.0.0.0/0` for simplicity during
  testing).
- After deploying both, update `ALLOWED_ORIGINS` in the backend `.env` to
  the frontend's live URL so CORS allows requests, and update the
  frontend's `BACKEND_URL` to the backend's live URL.
- Test end-to-end: register → login → profile → roadmap → upload → chat.

## API summary

| Method | Endpoint            | Auth | Description                          |
|--------|----------------------|------|---------------------------------------|
| POST   | /auth/register        | No   | Create a new user                     |
| POST   | /auth/login            | No   | Get a JWT access token                |
| GET    | /profile/              | Yes  | Get current user's profile            |
| PUT    | /profile/              | Yes  | Create/update profile                 |
| POST   | /roadmap/generate      | Yes  | Generate a new roadmap via Gemini     |
| GET    | /roadmap/              | Yes  | Get the saved roadmap                 |
| POST   | /files/upload          | Yes  | Upload & extract text from a document |
| GET    | /files/                | Yes  | List uploaded documents               |
| POST   | /chatbot/message        | Yes  | Send a chat message, get AI reply     |
| GET    | /chatbot/history        | Yes  | Get full chat history                 |
| DELETE | /chatbot/history        | Yes  | Clear chat history                    |

All authenticated endpoints require an `Authorization: Bearer <token>` header,
which the Streamlit frontend manages automatically after login.
