# Life Context Personalization Platform: Complete Technical Guide

This document is designed to give you a deep, end-to-end understanding of the **Blinkit Life Context Personalization Platform**. It covers the business problem, tech stack, data flow, AI fallback architecture, implementation details, and execution guide. It is structured to help you confidently explain the project and answer any technical or architectural questions in interviews.

---

## 1. What the Project Does (Product & Business Goal)

### The Core Problem
Quick-commerce platforms (like Blinkit) suffer from **repetitive purchase behaviors**. Most users buy only a limited set of daily essentials (e.g., milk, eggs, bread, snacks) and rarely explore other categories. 
When new, less frequent shopping needs arise (e.g., *Travel Essentials*, *Pet Supplies*, *Baby Care*, *Home Organization*), users immediately switch to competitors like Amazon or local stores. This is not due to a lack of product inventory on Blinkit, but rather a **consideration gap**—users simply do not think of Blinkit for these situations.

### The Solution
This platform addresses the consideration gap by **shifting from product recommendations to context inference**.
Instead of displaying a standard page of "Recommended Products" based on past item clicks, the system:
1. **Analyzes behavioral signals** (a user's recent searches, purchases, and viewed items).
2. **Infers the user's current life situation** (e.g., "Rahul is going on a trip" or "Sarah is starting a fitness journey").
3. **Re-organizes the homepage feed** around the user's specific **"Jobs-to-be-Done" (JTBD)** (e.g., "Prepare travel essentials", "Pack quick snacks") rather than standard grocery categories, instantly demonstrating Blinkit's relevance to their current situation.

---

## 2. The Technical Stack

- **Backend Framework**: **FastAPI** (Python 3) - chosen for its asynchronous execution, automatic validation (via Pydantic), and performance.
- **Frontend Dashboard**: **React** (TypeScript) with **Vite** - provides a fast, modern single-page-app development environment.
- **Styling**: **TailwindCSS v3** - utilized for rapid, clean, and highly customizable UI styling.
- **AI Inference Model**:
  - **Gemini 2.0-flash** (via Google Generative AI SDK) - Primary model for context inference and natural language reasoning.
  - **Llama 3.3-70b-versatile** (via Groq API) - Secondary backup model.
- **Heuristic Engine**: Custom token-matching keyword matcher (Zero-dependency fallback).
- **Data Storage**: Local JSON databases (`contexts.json`, `products.json`, `users.json`).

---

## 3. How the Project Works (Information Flow & Decision Engine)

Information flows in a clean, request-response cycle from the user interface down to the AI/heuristic engines and back:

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

### Detailed Breakdown of Key Modules

#### A. The LLM Fallback Chain (`services/llm/`)
Instead of `context_engine.py` directly importing Google or Groq libraries, the LLM is fully abstracted:
- `base.py` defines a standard `LLMProvider` protocol interface requiring a `name`, `is_available()`, and `infer(prompt)`.
- `FallbackLLMProvider` (in `__init__.py`) implements this interface. It accepts a list of providers (e.g. `[GeminiProvider, GroqProvider]`) and loops through them sequentially. If the primary provider fails (e.g., Gemini returns a 429 quota exception), it catches the error, logs it, falls back to Groq, and records the successful provider name in `last_used_provider.name`.

#### B. The Heuristic Fallback Engine (`infer_with_rules`)
If all LLM APIs fail or keys are absent, the system falls back to a deterministic **token-matching algorithm**:
1. It normalizes behavior lists and compares them to keyword arrays mapped to each of the 10 contexts in `contexts.json`.
2. It applies a **Signal Weighting** multiplier: `searches` = 3, `purchases` = 2, `views` = 1.
3. The scores are summed up for each context. The context with the highest score is chosen.
4. Confidence is computed as a ratio of the best score to the total score, bounded between `0.55` and `0.95`.
5. A dynamic reasoning explanation string is constructed by concatenating the matched keywords.
6. The source is returned as `"heuristic"`.

#### C. Experience Generator (`services/experience_generator.py`)
Once the context (e.g., "Traveller") is resolved, the experience generator takes over:
- It maps the resolved context to a dynamic spotlight banner headline (e.g. "Planning a Weekend Trip?").
- It reads the context's JTBD jobs and matches products to those jobs using a category-to-job mapper:
  - *"Travel Accessories"* $\rightarrow$ *"Prepare travel essentials"*
  - *"Snacks & Munchies"* $\rightarrow$ *"Pack quick snacks and hydration"*
  - *"Medicines & First Aid"* $\rightarrow$ *"Prepare first-aid and wellness kit"*
- Products are grouped under these jobs and sent to the UI, so they are laid out by *situation* rather than standard grocery categories.

---

## 4. Steps to Execute

### 1. Configure Keys
Make sure you have your API keys inside `.env` in the root directory:
```env
GEMINI_API_KEY=AQ.your_gemini_api_key
GROQ_API_KEY=gsk_your_groq_api_key
```

### 2. Start the Backend Server (FastAPI)
Run these commands from the root directory:
```bash
# Install backend requirements
python3 -m pip install -r requirements.txt

# Run backend main file
python3 backend/main.py
```
*Note: The server will run on `http://localhost:8000`.*

### 3. Start the Frontend Dev Server (React)
Open a new terminal window, navigate to the `frontend/` folder, and run:
```bash
cd frontend

# Install package dependencies
npm install

# Start Vite server
npm run dev
```
*Note: The React dashboard will open on `http://localhost:5173/`.*

### 4. Run Tests
To run backend endpoints and engine tests, go to the root directory and run:
```bash
pytest
```

---

## 5. How to Use and Navigate Around the Project

The simulator interface is divided into two primary sections:

### 1. Left Side: Simulation Console & AI Explainability
- **Simulate User Profile**: Choose from 10 different preset cards (e.g., *Sarah (Fitness)*, *Rahul (Traveller)*, *Amit (Pet Parent)*). Clicking any card instantly populates the behavior signal console and triggers context generation.
- **Behaviour Signal Console**: Displays the raw values for searches, purchases, and views. You can edit these lists manually and click **"Run Context Inference"** to see how the engine handles arbitrary custom shopping scenarios.
- **AI Explainability Panel**: Shows:
  - The inferred context (e.g., *Festival Shopper*).
  - A confidence score gauge (0-100%).
  - The inference source badge (`gemini`, `groq`, or `heuristic`), telling you exactly which system served the request.
  - The natural language reasoning explaining *why* the AI made that decision.

### 2. Right Side: Homepage Feed Preview
- Renders the personalized shopping feed.
- **Spotlight Hero Banner**: Features a colored gradient corresponding to the context and displays the context-specific headline and subtitle.
- **Contextual Feed sections**: Shows the inventory grouped under job-oriented rows (like *"Gym workout preparation"* rather than just *"Gear"*). Each product card displays an image, rating, price, and "ADD" button.
