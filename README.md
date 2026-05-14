# AgriGuard AI

**AI-Powered Low-Pesticide & Traceability Platform for UK Food Exporters**

## Project Structure

- `apps/api/` — FastAPI backend (YOLOv8 detection, Celery, PostgreSQL)
- `apps/web/` — Next.js 15 frontend (premium landing + dashboard)
- Full production-ready MVP for Innovator Founder Visa + YC pitch

## Quick Start

```bash
# Backend
cd apps/api
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend
cd apps/web
npm install
npm run dev
```

## Deployed
- Frontend: [Vercel]
- Backend: [Railway]

Built for Hamza Ahmed — UK Innovator Founder Visa 2026