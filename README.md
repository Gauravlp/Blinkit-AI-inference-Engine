# Blinkit AI Context Personalization System (MVP)

An AI-powered quick-commerce personalization platform designed to dynamically infer a shopper's real-life context from behavioral signals (searches, purchases, views) and reorganize the home shopping feed around specific **"Jobs-to-be-Done" (JTBD)** instead of traditional flat grocery categories.

## 🚀 Key Features

- **Dynamic Context Inference**: Analyzes user behavior logs to detect the active context (e.g., *Traveller*, *Fitness Journey*, *New Parent*) with confidence scores.
- **Robust LLM Fallback Chain**: Automatically routes text-generation requests through a provider chain (**Gemini 2.0-flash** $\rightarrow$ **Groq Llama 3** $\rightarrow$ **Heuristic Rules Fallback**).
- **Personalized Feed Generation**: Restructures homepage layout to map matching inventory products directly under context-specific jobs.
- **Interactive Simulator Dashboard**: Developer console to load preset profiles, run custom signals, inspect real-time confidence gauges, and preview the personalized home feed.

---

## 📸 Sample Case Screenshots

Below are demonstrations of how the platform adapts its banner spotlight and groups products dynamically when different profiles are selected.

### Case 1: Rahul (Travelling Soon Profile)
Infers the **"Traveller"** context, triggering a custom banner gradient and grouping products under specific trip preparation tasks.
![Rahul Traveller Demo](screenshots/traveller.png)

### Case 2: Sarah (Fitness Goal Profile)
Infers the **"Fitness Journey"** context, spotlighting health supplements, organic food, and workout gear.
![Sarah Fitness Demo](screenshots/fitness.png)

### Case 3: Amit (New Puppy Parent Profile)
Infers the **"Pet Parent"** context, structuring the feed to prioritize dog kibble, grooming supplies, and play toys.
![Amit Pet Parent Demo](screenshots/pet_parent.png)

---

## 🛠️ Technical Stack

- **Backend**: FastAPI (Python 3)
- **Frontend**: React (TypeScript, Vite, TailwindCSS v3)
- **AI Model Orchestration**:
  - Primary: **Gemini 2.0-flash** (Google Generative AI SDK)
  - Backup: **Llama 3.3-70b-versatile** (Groq API)
  - Offline Fallback: Custom token-matching keyword matcher
- **Data Storage**: Local JSON files (no external databases required)

---

## 🔄 Information Flow & Architecture

```
[React Frontend Simulator] (User Profile Selected)
            │
            ▼ (POST /api/experience with searches/purchases/views)
[FastAPI Router] (Validates payload using Pydantic)
            │
            ▼ (Calls ContextEngine.infer_context)
[AI Context Engine] (Runs sequential LLM Fallback Coordinator)
            ├── 1. GeminiProvider (Tries API call) ──► [Success] ────┐
            │          └── [429 Quota / Network Error Fallback]       │
            ├── 2. GroqProvider (Tries API call) ───► [Success] ────┤
            │          └── [API Key Missing / Error Fallback]        │
            └── 3. Heuristic Engine (Token matching fallback) ───────┼──► [Returns ContextName]
                                                                     │
            ┌────────────────────────────────────────────────────────┘
            ▼
[Experience Generator] (Loads contexts.json & products.json)
            ├── 1. Grabs dynamic Banner Spotlight (Headline & Subtitle)
            └── 2. Maps product categories to specific Jobs-to-be-Done
                    e.g. "Travel Accessories" ──► "Prepare travel essentials"
            │
            ▼ (Returns structured layout JSON)
[React Frontend] (Renders Gradient Banner and grids of products grouped by Job)
```

---

## 💻 Setup & Execution Guide

### Prerequisite Configuration
Ensure you have a `.env` file in the root directory containing your API keys:
```env
GEMINI_API_KEY=your-gemini-key
GEMINI_MODEL=gemini-2.0-flash
GROQ_API_KEY=your-groq-key
GROQ_MODEL=llama-3.3-70b-versatile
HOST=0.0.0.0
PORT=8000
```

### 1. Run the FastAPI Backend Server
```bash
# Install dependencies
python3 -m pip install -r requirements.txt

# Start backend server (runs on http://localhost:8000)
python3 backend/main.py
```

### 2. Run the React Frontend Simulator
```bash
cd frontend

# Install packages
npm install

# Start Vite dev server (runs on http://localhost:5173)
npm run dev
```

### 3. Run Backend Test Suite
```bash
pytest
```
