# VAARADHI — Voice-First Civic Service Guidance Assistant

VAARADHI is an independent, voice-first civic service guidance assistant designed to help Indian citizens understand certificates, required documents, fees, and counter procedures at MeeSeva centres, banks, post offices, and other civic institutions.

## Milestone 1: Digital Service Desk Homepage

Current milestone implements only the modular **React + Vite** homepage UI:

- Original **VAARADHI** bridge emblem & branding with **Light / Dark mode** toggle (`localStorage` persisted)
- **"Welcome to Your Service Centre"** digital public-service desk layout
- **4 Institution Categories** (`MeeSeva Centre`, `Banks`, `Post Office`, `Other Civic Services`)
- Single unified **Branch / Location** selector & custom input displayed once in the active desk bar
- Central circular **"Speak Now"** microphone desk (`"How can I help you today?"`) with browser Web Speech API support and graceful fallback
- Alternative **text input** bar with desk context preview
- **Telugu, Hindi, and English** UI language switcher
- **Dynamic services panel** adapting to the selected institution

## Running Locally

```bash
cd frontend
npm install
npm run dev
```

Lint & production build:

```bash
cd frontend
npm run lint
npm run build
```
