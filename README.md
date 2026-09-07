# Atmos Climate Risk Agent

## Local development

Backend:

```powershell
cd backend
Copy-Item .env.example .env
# Add your real OPENWEATHER_API_KEY to .env
python -m uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```

## Production deployment

### Backend on Render

Create a Render Blueprint from this repository. `render.yaml` configures the
`atmos-climate-risk-api` service with this start command:

```text
uvicorn src.api.main:app --host 0.0.0.0 --port $PORT
```

In Render, set `OPENWEATHER_API_KEY` to the real secret. The configured production
CORS origins are the Firebase Hosting domains. If Render assigns a different URL,
update `frontend/.env.production` before rebuilding the frontend.

### Frontend on Firebase Hosting

The configured Firebase project ID is `atmos-climate-risk-pk`, giving these URLs
after the Firebase project exists and Hosting is deployed:

- https://atmos-climate-risk-pk.web.app
- https://atmos-climate-risk-pk.firebaseapp.com

Deploy from the repository root:

```powershell
cd frontend
npm ci
npm run build
cd ..
npx firebase-tools login
npx firebase-tools projects:create atmos-climate-risk-pk --display-name "Atmos Climate Risk"
npx firebase-tools deploy --only hosting
```

Project creation is needed only once. If that globally unique project ID is already
taken, choose another ID and update `.firebaserc`, `render.yaml`, and the backend
`CORS_ORIGINS` value to match.
