# BEARLINGO
Nền tảng học ngoại ngữ đa ngôn ngữ. Hiện mới có nền móng.

Backend (Python 3.12):
    cd backend
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload
    python -m pytest

Frontend (Node 22), ở terminal khác:
    cd frontend
    npm install
    npm run dev
    npm run build
