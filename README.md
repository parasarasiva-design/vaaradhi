# VAARADHI

**A Voice-First Multilingual Civic Service Guidance Assistant for Indian Citizens**

> **Important Disclaimer:** Vaaradhi is an independent citizen service guidance assistant. It is **not** affiliated with any government agency, Andhra Pradesh MeeSeva, Grama/Ward Sachivalayam, bank, or postal authority. Always confirm exact fees, local counter requirements, and processing timelines at your nearest service centre or official government portal.

---

## Problem Statement & Motivation

Every day, millions of Indian citizens visit MeeSeva centres, banks, post offices, and municipal counters to apply for essential certificates or update records—only to lose a day's wages and wait in long queues because a required supporting document, affidavit, or branch form was missing. Official rules vary by sub-case (for example, regular vs. late birth registration, or general vs. passport residence certificates) and are often scattered across English-heavy portals and circulars.

## Proposed Solution

**Vaaradhi** ("bridge") provides a calm, accessible **digital service assistance desk** rather than a generic chatbot. Citizens select their institution, branch/location (localized demo presets or a custom location), and preferred language (**English**, **Telugu**, or **Hindi**), then speak or type their question. Vaaradhi asks short clarifying follow-up questions when needed, returns an accurate document checklist grounded in official portal references, reads the guidance aloud when a compatible voice is available, lets citizens review and open a WhatsApp checklist, and collects anonymous feedback stored in SQLite without altering verified civic requirements.

---

## Main Features & Capabilities

- **Voice-First Multilingual Desk**: Supports **English (`en-IN`)**, **Telugu (`te-IN`)**, and **Hindi (`hi-IN`)** with browser-based speech recognition (`SpeechRecognition` / `webkitSpeechRecognition`) and an always-available text input fallback.
- **Locale-Aware Text-to-Speech (TTS)**: Reads responses aloud using matching `en-IN`, `te-IN`, or `hi-IN` voices (`Listen`, `Stop Audio`, `Repeat`), waiting asynchronously for `voiceschanged` before falling back. Strictly avoids reading Telugu or Hindi text with an English voice when no native voice is installed.
- **Verified Andhra Pradesh MeeSeva Checklists**:
  - **Birth Certificate** (already registered within 1 year, Late Registration > 1 year, corrections)
  - **Income Certificate** (salaried, agriculture, daily wage/self-employed, ITR payers, Rice/Ration Card check)
  - **Caste / Integrated Certificate** (Community, Nativity & Date of Birth; student/minor vs. adult; existing family caste proof check)
  - **Residence Certificate** (General vs. Passport format; utility/house tax proof check)
- **Interactive Follow-Up Questions**: Refines the document list based on the citizen's exact situation.
- **Accuracy & Honesty Guardrails**: Cites official portals (`https://ap.meeseva.gov.in/`, `https://cdma.ap.gov.in/`) with a `Last Verified` date (`2026-11-29`). Unverified fees, timelines, and local counter rules are marked **"Confirm at Counter"**.
- **Reviewable WhatsApp Checklist**: Generates a clean, editable checklist and `https://wa.me/?text=...` Click-to-Chat link. Nothing is sent automatically.
- **Anonymous Citizen Feedback (SQLite)**: Multilingual **Share Feedback** card below the WhatsApp checklist (`Was the information helpful?`, `Was the document checklist accurate?`, `1–5` star rating, optional suggestions) saved to SQLite via `POST /api/feedback` without collecting personal details or mutating verified document checklists.
- **Translated Institutions & Demo Locations**: Translates generic institution labels and demo branch options across English, Telugu, and Hindi, includes an **Other / Custom Location** option, and preserves selected institution, branch, and service across language switches.
- **Accessible Light & Dark Themes**: Persisted via `localStorage`, responsive across desktop, tablet, and mobile viewports.

---

## Technology Stack

- **Frontend**: React 19, Vite 8, CSS custom properties (Light & Dark themes), Lucide React icons, Browser Web Speech API (`SpeechRecognition` & `speechSynthesis`)
- **Backend**: Python 3.13, FastAPI, Uvicorn, Pydantic, SQLite (`sqlite3`)
- **Containerization**: Docker & Docker Compose

---

## Project Architecture & Folder Structure

```text
vaaradhi/
├── .gitignore                        # Excludes venv, node_modules, dist, .env, *.db, logs
├── README.md
├── docker-compose.yml                # Multi-container setup for frontend & backend
├── backend/
│   ├── Dockerfile
│   ├── .env.example                  # Sample backend environment variables
│   ├── requirements.txt              # Pinned Python dependencies
│   ├── main.py                       # FastAPI app, CORS, and REST endpoints
│   ├── data/
│   │   ├── __init__.py
│   │   └── ap_meeseva_services.py    # Verified AP MeeSeva & general civic data
│   ├── services/
│   │   ├── __init__.py
│   │   ├── feedback_store.py         # SQLite anonymous feedback persistence
│   │   └── guidance_engine.py        # Multilingual matcher, Demo Mode, optional Gemini, WhatsApp builder
│   └── tests/
│       └── test_guidance.py          # Backend unit test suite
└── frontend/
    ├── Dockerfile
    ├── .env.example                  # Sample VITE_API_BASE_URL config (no secrets)
    ├── index.html
    ├── package.json
    └── src/
        ├── App.jsx                   # Desk state, theme persistence, API integration
        ├── App.css                   # Responsive light/dark civic-portal styles
        ├── index.css                 # Theme color tokens & typography
        ├── services/
        │   └── api.js                # FastAPI HTTP client for guidance & feedback
        ├── data/
        │   └── civicData.js          # Localized UI copy, institutions, demo branches, service cards
        └── components/
            ├── ActiveDeskBanner.jsx      # Selected institution & single demo/custom location picker
            ├── DynamicServicesPanel.jsx  # Institution-specific quick service cards
            ├── FeedbackSection.jsx       # Multilingual Share Feedback form
            ├── Footer.jsx                # Accessibility note & independent disclaimer
            ├── GuidanceResponseCard.jsx  # Checklist, follow-ups, TTS controls, WhatsApp & feedback
            ├── Header.jsx                # Branding, language switcher, light/dark toggle
            ├── InstitutionSelector.jsx   # 4 institution category cards
            ├── VaaradhiLogo.jsx          # Original bridge emblem SVG
            └── VoiceDeskCenter.jsx       # Hero, "Speak Now" mic button, text fallback
```

---

## Current Supported Institutions & Services

| Institution Category | Support Level | Covered Services |
| :--- | :--- | :--- |
| **MeeSeva Centre (Andhra Pradesh)** | **Full Verified Guidance & Follow-ups** | Birth Certificate, Income Certificate, Caste / Integrated Certificate, Residence Certificate |
| **Banks** *(generic demo branches)* | **General Preparation Guidance** | General KYC / Re-KYC, passbook & counter prep (marked for branch confirmation) |
| **Post Office** *(demo branches)* | **General Preparation Guidance** | General savings, IPPB & Aadhaar counter prep (marked for local post office confirmation) |
| **Other Civic Services** *(demo desks)* | **General Preparation Guidance** | General ration, voter, municipal & passport prep (marked for department confirmation) |

*Note: Dropdown locations are generic sample locations provided for demonstration purposes (with an **Other / Custom Location** option), without inventing real bank branch names.*

---

## Demo Mode (No API Key Required)

By default (`DEMO_MODE=true`), Vaaradhi runs on its curated, verified Andhra Pradesh MeeSeva dataset in `backend/data/ap_meeseva_services.py`:
- **Zero paid API keys required.**
- **Zero risk of hallucinated fees or fake requirements.**
- **Optional AI Polishing**: If you copy `backend/.env.example` to `backend/.env`, set `DEMO_MODE=false`, and supply `GEMINI_API_KEY`, the backend optionally polishes plain-language explanations via the Gemini REST API while staying grounded in the verified checklist. If the key is missing or the API fails, it automatically falls back to Demo Mode.

---

## Setup Instructions (Windows)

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
Copy-Item .env.example .env   # Optional; defaults to http://127.0.0.1:8000
npm.cmd run dev -- --port 5173 --strictPort
```
*(Using `npm.cmd` avoids Windows PowerShell `npm.ps1` execution policy blocks if script execution is restricted.)*

Open `http://localhost:5173/` in your browser.

---

## Running with Docker Compose

From the project root:

```powershell
docker compose up --build
```

- Frontend: `http://localhost:5173`
- Backend API: `http://127.0.0.1:8000`

*(Note: `docker-compose.yml` is provided for containerized setups; check that Docker Desktop is installed and running before executing.)*

---

## Production Deployment (Render + Vercel)

### 1. Deploy Backend on Render (FastAPI)

1. Create a new **Web Service** on Render connected to `https://github.com/parasarasiva-design/vaaradhi`.
2. Set **Root Directory** to `backend`.
3. Choose **Python 3** (or **Docker** using `backend/Dockerfile`):
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Configure Render **Environment Variables**:
   - `DEMO_MODE=true` *(works without any paid API key)*
   - `PYTHON_VERSION=3.13.7` *(recommended when using native Python runtime)*
   - `ALLOWED_ORIGINS=https://your-app.vercel.app` *(update once Vercel URL is created; comma-separated for multiple domains)*
   - `ALLOWED_ORIGIN_REGEX=https://.*\.vercel\.app` *(optional, allows Vercel preview URLs)*
   - `GEMINI_API_KEY=` *(optional; only needed if setting `DEMO_MODE=false`)*
5. Verify deployment by opening `https://<your-render-service>.onrender.com/health`.

### 2. Deploy Frontend on Vercel (React + Vite)

1. Import `https://github.com/parasarasiva-design/vaaradhi` into Vercel.
2. Set **Root Directory** to `frontend`.
3. Confirm build settings (auto-detected for Vite):
   - **Framework Preset:** `Vite`
   - **Build Command:** `npm run build`
   - **Output Directory:** `dist`
4. Add Vercel **Environment Variable**:
   - `VITE_API_BASE_URL=https://<your-render-service>.onrender.com` *(no trailing slash)*
5. Deploy, then copy your live Vercel URL (e.g., `https://vaaradhi.vercel.app`) into Render's `ALLOWED_ORIGINS` (or `FRONTEND_URL`) environment variable and redeploy/restart Render if needed.

---

## API Endpoints

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/` | Returns welcome message, running status, and active `demo_mode` boolean. |
| `GET` | `/health` | Health check returning `status`, `demo_mode`, `verified_ap_meeseva_services` count, and `last_verified` date. |
| `GET` | `/api/services?institution=meeseva&language=en` | Lists supported services for an institution in `en`, `te`, or `hi`. |
| `POST` | `/api/guidance` | Accepts `{ query, institution, branch, language, service_id, follow_up_answers }` and returns structured documents, follow-up questions, steps, source URLs, confirmation notes, and a WhatsApp Click-to-Chat link (`422` on blank query). |
| `POST` | `/api/whatsapp-preview` | Accepts `{ message }` and returns the URL-encoded `https://wa.me/?text=...` Click-to-Chat link. |
| `POST` | `/api/feedback` | Validates and stores anonymous citizen feedback (`institution_id`, `service_id`, `language`, `was_helpful`, `checklist_accurate`, `rating` 1–5, optional `suggestions`) in SQLite. |

---

## Testing Instructions

From the project root (`vaaradhi/`):

1. **Backend Unit Tests:**
   ```powershell
   .\backend\venv\Scripts\python.exe -m unittest discover -s backend/tests -v
   ```
2. **Frontend Linting (`oxlint`):**
   ```powershell
   npm.cmd --prefix frontend run lint
   ```
3. **Frontend Production Build:**
   ```powershell
   npm.cmd --prefix frontend run build
   ```

---

## Privacy & Data-Handling Approach

- **Anonymous Feedback Only**: `POST /api/feedback` stores only `institution_id`, `service_id`, `language`, helpfulness/accuracy selections, star rating (`1–5`), optional suggestions, and a UTC timestamp in local SQLite (`backend/data/vaaradhi_feedback.db`, ignored by Git). No names, phone numbers, Aadhaar numbers, emails, or IP addresses are collected.
- **Verified Rules Never Auto-Change**: Feedback is used solely for human review; verified AP MeeSeva requirements are never automatically altered from user submissions.
- **Local Theme Preference Only**: Only the user's light/dark theme choice (`vaaradhi_theme`) is stored in browser `localStorage`.
- **No Automatic Messaging**: WhatsApp checklists are previewed locally in an editable box and only open `https://wa.me/?text=...` when the citizen explicitly clicks **Open in WhatsApp**.
- **No Exposed Secrets**: Frontend code contains zero API keys; optional backend credentials live exclusively in server-side `.env` (excluded by `.gitignore`).

---

## Current Limitations & Future Scope

- **Browser/OS Voice Availability**: Browser `SpeechRecognition` (`en-IN`, `te-IN`, `hi-IN`) works primarily in Chromium-based browsers, and `speechSynthesis` requires an installed Telugu (`te-IN`) or Hindi (`hi-IN`) voice on the device/browser (such as Microsoft Edge's online Natural voices or a Windows Speech voice pack). When a native Telugu or Hindi voice is absent, spoken playback is skipped with an explanatory notice instead of using an English voice.
- **Service Coverage**: Detailed conditional checklists currently cover the 4 core Andhra Pradesh MeeSeva services; Banks, Post Office, and Other Civic Services currently offer general counter preparation guidance.
- **Future Scope**:
  - Expand verified checklists to additional AP MeeSeva, banking, and postal workflows.
  - Add server-side Indic neural TTS so natural Telugu and Hindi audio plays reliably on every device without OS voice-pack installation.
  - Add an admin review dashboard and optional cloud database (e.g., Firebase Firestore) for deployed multi-region usage.
