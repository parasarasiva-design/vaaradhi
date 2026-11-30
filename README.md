# VAARADHI — Voice-First Civic Service Guidance Assistant

**Built for the Scalar × Wispr Hackathon**

VAARADHI ("bridge") is a voice-first, multilingual civic service guidance assistant that helps Indian citizens understand required documents, eligibility context, and application procedures before visiting MeeSeva centres, banks, post offices, and local civic offices.

> **Independent Citizen Tool:** Vaaradhi is an independent student/hackathon prototype and is **not** affiliated with any government agency, Andhra Pradesh MeeSeva, Grama/Ward Sachivalayam, bank, or India Post. Always confirm exact fees, counter rules, and turnaround timelines at your local service centre or official government portal.

---

## Links & Deployment

- **Public GitHub Repository:** https://github.com/parasarasiva-design/vaaradhi
- **Live Frontend (Vercel):** Deployed on Vercel *(add your live `https://vercel.com/vaaradhi/vaaradhi` URL here)*
- **Live Backend API Docs (Render):** Deployed on Render *(Swagger UI available at `[https://<your-render-service>.onrender.com/docs](https://vaaradhi-el29.onrender.com/docs)`)*

---

## Problem Statement

Citizens visiting MeeSeva centres, banks, post offices, and municipal counters often wait in long queues only to be turned away because a supporting proof, affidavit, or sub-case requirement was missing. Official document checklists vary depending on the applicant's exact scenario (such as regular vs. delayed birth registration, or general vs. passport residence certificates) and are frequently scattered across English-heavy PDFs and portals.

## Proposed Solution

Vaaradhi provides a calm, accessible **digital service assistance desk** rather than a conventional chatbot. Citizens select an institution category, choose a sample or custom branch/location, pick **English**, **Telugu**, or **Hindi**, and either speak or type their question. Vaaradhi matches the request to verified civic guidance, asks clarifying follow-up questions to tailor the checklist, reads guidance aloud when a compatible device voice is installed, generates a reviewable WhatsApp checklist, and records anonymous feedback in SQLite without altering verified requirements.

## Target Users & Impact

- **Target Users:** Indian citizens—including first-time applicants, students, senior citizens, and regional-language speakers—preparing documents for certificates and civic counter visits, as well as local digital-assistance volunteers.
- **Intended Impact:** Helps citizens prepare the right documents before visiting a counter, reduces avoidable return trips caused by missing paperwork, and improves accessibility through Telugu, Hindi, and English support with voice-first and text-fallback options.

---

## Key Features (Implemented in Current MVP)

- **4 Institution Categories & Dynamic Services:** Covers **MeeSeva Centre**, **Banks**, **Post Office**, and **Other Civic Services** with institution-specific service cards and localized sample branch/location options (labelled for demonstration purposes) plus **Other / Custom Location**.
- **Verified Andhra Pradesh MeeSeva Checklists:** Detailed multilingual guidance and interactive follow-up tailoring for:
  - **Birth Certificate** (already registered within 1 year, Late Registration > 1 year, corrections)
  - **Income Certificate** (salaried, agriculture, daily wage/self-employed, ITR payers, Rice/Ration Card check)
  - **Caste / Integrated Certificate** (Community, Nativity & Date of Birth; student/minor vs. adult; family caste proof check)
  - **Residence Certificate** (General vs. Passport format; utility/house tax proof check)
- **Voice-First Input & Text Fallback:** Browser `SpeechRecognition` (`en-IN`, `te-IN`, `hi-IN`) with graceful handling for denied permissions, silent audio, and unsupported browsers, paired with a clear text input bar.
- **Locale-Aware Text-to-Speech (TTS):** **Listen**, **Stop Audio**, and **Repeat** controls using `window.speechSynthesis` with async `voiceschanged` detection. Strictly blocks English voices from reading Telugu or Hindi text, displaying a helpful fallback notice when a native Telugu/Hindi voice is not installed on the device.
- **Accuracy & Source Transparency:** Cites official portals (`https://ap.meeseva.gov.in/`, `https://cdma.ap.gov.in/`) with `Last Verified: 2026-11-29`. Unverified fees and processing timelines are marked **"Confirm at Counter"**.
- **Reviewable WhatsApp Checklist:** Editable checklist preview and `https://wa.me/?text=...` Click-to-Chat link (nothing is sent automatically).
- **Anonymous Citizen Feedback (SQLite):** Multilingual **Share Feedback** card (`Was the information helpful?`, `Was the document checklist accurate?`, `1–5` star rating, optional suggestions) stored via `POST /api/feedback` without PII or automatic rule mutation.
- **Zero-Key Demo Mode + Optional Gemini Support:** Works completely offline/free in Demo Mode (`DEMO_MODE=true`), with optional server-side Gemini phrasing polish when `GEMINI_API_KEY` is configured.
- **Accessible Light & Dark Themes:** Persisted via `localStorage` and responsive across desktop, tablet, and mobile screens.

---

## Technology Stack

- **Frontend:** React 19, Vite 8, CSS Custom Properties (Light & Dark themes), Lucide React, Browser Web Speech API (`SpeechRecognition` & `speechSynthesis`)
- **Backend:** Python 3.13, FastAPI, Uvicorn, Pydantic, SQLite (`sqlite3`)
- **Containerization & Hosting:** Docker, Docker Compose, Vercel (frontend), Render (backend)

---

## System Architecture

```mermaid
flowchart LR
    Citizen["Citizen Browser\n(React + Vite · Web Speech API)"]
    API["FastAPI Backend\n(/api/guidance · /api/feedback · /api/services)"]
    Engine["Guidance Engine\n(Multilingual Matcher & Checklist Builder)"]
    KB[("Verified AP MeeSeva\nDataset (Read-Only)")]
    DB[("SQLite Feedback Store\n(citizen_feedback)")]
    Gemini["Optional Gemini REST API\n(Grounded Summary Polish)"]

    Citizen -- "HTTPS JSON (VITE_API_BASE_URL)" --> API
    API --> Engine
    Engine --> KB
    Engine -. "Optional if DEMO_MODE=false\n& GEMINI_API_KEY set" .-> Gemini
    API -- "Anonymous Feedback" --> DB
    Citizen -- "User-Triggered Click-to-Chat" --> WA["WhatsApp (wa.me)"]
```

### Folder Structure

```text
vaaradhi/
├── .dockerignore
├── .gitignore
├── README.md
├── docker-compose.yml
├── docs/
│   └── screenshots/
│       ├── vaaradhi-desktop-guidance.png
│       └── vaaradhi-mobile-dark.png
├── backend/
│   ├── .dockerignore
│   ├── Dockerfile
│   ├── .env.example
│   ├── requirements.txt
│   ├── main.py
│   ├── data/
│   │   ├── __init__.py
│   │   └── ap_meeseva_services.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── feedback_store.py
│   │   └── guidance_engine.py
│   └── tests/
│       └── test_guidance.py
└── frontend/
    ├── .dockerignore
    ├── Dockerfile
    ├── .env.example
    ├── index.html
    ├── package.json
    └── src/
        ├── App.jsx
        ├── App.css
        ├── index.css
        ├── services/
        │   └── api.js
        ├── data/
        │   └── civicData.js
        └── components/
            ├── ActiveDeskBanner.jsx
            ├── DynamicServicesPanel.jsx
            ├── FeedbackSection.jsx
            ├── Footer.jsx
            ├── GuidanceResponseCard.jsx
            ├── Header.jsx
            ├── InstitutionSelector.jsx
            ├── VaaradhiLogo.jsx
            └── VoiceDeskCenter.jsx
```

---

## How the Application Works

1. **Select Service Context:** Pick an institution, choose a sample branch/location (or **Other / Custom Location**), and select **English**, **తెలుగు**, or **हिन्दी**.
2. **Ask by Voice or Text:** Tap **Speak Now** (uses browser speech recognition in `en-IN`, `te-IN`, or `hi-IN`) or type a question / tap a quick service card.
3. **Tailor & Review Checklist:** React calls `POST /api/guidance`. Follow-up answers refine the checklist dynamically; **Listen / Stop Audio / Repeat** reads it aloud when a matching voice is available.
4. **Export & Share Feedback:** Review/edit the generated WhatsApp checklist and click **Open in WhatsApp**, then optionally submit anonymous feedback via **Share Feedback** (`POST /api/feedback`).

---

## Screenshots

### Desktop Light Mode — Follow-up Questions & Tailored Document Checklist
![Vaaradhi Desktop Guidance View](docs/screenshots/vaaradhi-desktop-guidance.png)

### Mobile Dark Mode — Responsive Document Checklist
![Vaaradhi Mobile Dark Mode View](docs/screenshots/vaaradhi-mobile-dark.png)

---

## Local Installation & Setup (Windows)

### Prerequisites
- **Python 3.13+**
- **Node.js 20+** and **npm**

### 1. Backend Setup (FastAPI)

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env   # Optional; Demo Mode works without .env
..\backend\venv\Scripts\uvicorn.exe main:app --app-dir . --host 127.0.0.1 --port 8000
```
*(Or from the project root: `.\backend\venv\Scripts\uvicorn.exe main:app --app-dir backend --host 127.0.0.1 --port 8000`)*

### 2. Frontend Setup (React + Vite)

In a second PowerShell terminal:

```powershell
cd frontend
npm.cmd install
Copy-Item .env.example .env   # Optional; defaults to http://127.0.0.1:8000 in Vite dev mode
npm.cmd run dev -- --port 5173 --strictPort
```

Open `http://localhost:5173/` in your browser (Swagger API docs: `http://127.0.0.1:8000/docs`).

---

## Environment Variable Configuration

### Backend (`backend/.env` — see `backend/.env.example`)
| Variable | Default / Example | Description |
| :--- | :--- | :--- |
| `HOST` | `0.0.0.0` | Host binding when running `python main.py` |
| `PORT` | `8000` | Server port (injected automatically by Render) |
| `ALLOWED_ORIGINS` | `http://localhost:5173,http://127.0.0.1:5173` | Comma-separated allowed CORS origins (add your Vercel URL) |
| `FRONTEND_URL` | `https://your-app.vercel.app` | Optional single frontend origin merged into CORS |
| `ALLOWED_ORIGIN_REGEX` | `https://.*\.vercel\.app` | Optional regex for Vercel preview deployments |
| `FEEDBACK_DB_PATH` | *(empty -> `backend/data/vaaradhi_feedback.db`)* | SQLite file path for anonymous feedback |
| `DEMO_MODE` | `true` | Uses curated verified AP MeeSeva data with no API key |
| `GEMINI_API_KEY` | *(empty)* | Optional server-side Gemini key (used only if `DEMO_MODE=false`) |

### Frontend (`frontend/.env` — see `frontend/.env.example`)
| Variable | Default / Example | Description |
| :--- | :--- | :--- |
| `VITE_API_BASE_URL` | `https://your-render-service.onrender.com` | Backend base URL used in production builds (local dev defaults to `http://127.0.0.1:8000`) |

---

## Docker Instructions

Run both services in containers with persistent SQLite storage from the project root (`vaaradhi/`):

```powershell
docker compose up --build
```

- **Frontend:** `http://localhost:5173`
- **Backend API:** `http://localhost:8000`
- **Swagger API Docs:** `http://localhost:8000/docs`

**How Docker is configured:**
- Runs in zero-key **Demo Mode** (`DEMO_MODE=true`) out of the box with no secrets required.
- Sets `VITE_API_BASE_URL=http://localhost:8000` so the React app running in your browser communicates with the exposed FastAPI container, and sets `ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173` on the backend.
- Persists SQLite citizen feedback across container restarts and rebuilds using the named Docker volume `vaaradhi_sqlite_data` mounted at `/app/sqlite_data` (`FEEDBACK_DB_PATH=/app/sqlite_data/vaaradhi_feedback.db`).

To stop the containers while keeping your saved SQLite volume:

```powershell
docker compose down
```

---

## Production Deployment (Render + Vercel)

1. **Render (Backend):** Root Directory `backend`, Build Command `pip install -r requirements.txt`, Start Command `uvicorn main:app --host 0.0.0.0 --port $PORT`. Set `DEMO_MODE=true`, `PYTHON_VERSION=3.13.7`, and `ALLOWED_ORIGINS=https://<your-app>.vercel.app`.
2. **Vercel (Frontend):** Root Directory `frontend`, Framework `Vite`, Build Command `npm run build`, Output Directory `dist`. Set `VITE_API_BASE_URL=https://<your-render-service>.onrender.com`.

---

## API Endpoints

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/` | Welcome message, status, and `demo_mode` flag |
| `GET` | `/health` | Health check with verified service count (`4`) and `last_verified` date |
| `GET` | `/api/services` | Lists institution services (`institution`, `language` query params) |
| `POST` | `/api/guidance` | Returns structured checklist, follow-up questions, steps, official URLs, and WhatsApp link |
| `POST` | `/api/whatsapp-preview` | Encodes a checklist message into a `https://wa.me/?text=...` link |
| `POST` | `/api/feedback` | Validates and stores anonymous citizen feedback in SQLite |

---

## Testing Instructions

From the project root (`vaaradhi/`):

```powershell
.\backend\venv\Scripts\python.exe -m unittest discover -s backend/tests -v
npm.cmd --prefix frontend run lint
npm.cmd --prefix frontend run build
```

---

## Current Limitations & Future Scope

### Current Limitations
- **Speech & TTS Device Dependency:** Browser `SpeechRecognition` (`en-IN`, `te-IN`, `hi-IN`) works primarily in Chromium-based browsers, and `speechSynthesis` requires an installed Telugu (`te-IN`) or Hindi (`hi-IN`) voice on the user's device/browser (such as Microsoft Edge's online Natural voices or Windows Speech voice packs). Without a matching voice installed, Vaaradhi displays a fallback notice instead of using an English voice.
- **Curated Service Depth:** Detailed conditional checklists currently cover the 4 core Andhra Pradesh MeeSeva services; **Banks**, **Post Office**, and **Other Civic Services** provide general counter preparation guidance marked for local confirmation.
- **Ephemeral SQLite on Free Hosting:** On Render's free tier, the local SQLite feedback database persists while the container is running and resets on redeploy/spin-down unless attached to persistent storage (local Docker Compose preserves it via the `vaaradhi_sqlite_data` volume).

### Proposed Future Improvements (Not Yet Implemented)
- Server-side Indic neural Text-to-Speech so natural Telugu and Hindi voice output works consistently across all devices and browsers.
- Expanded verified checklists for additional state services, banking workflows, and postal schemes.
- Persistent cloud database storage (e.g., PostgreSQL or Firestore) and a review dashboard for aggregated citizen feedback.
