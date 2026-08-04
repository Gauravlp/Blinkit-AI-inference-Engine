# Implementation Plan: Blinkit AI Context Inference System

This document presents the implementation plan for the Life Context Intelligence Platform. This plan is derived directly from the requirements in [context.md](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/docs/context.md) and the technical design in [architecture.md](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/docs/architecture.md).

---

## Technical Flow Overview

The implementation maps exactly to the five components outlined in the architecture:

```
 User Behaviour (Mocked Searches/Purchases/Views)
                       │
                       ▼
 AI Context Engine (Gemini LLM / Heuristic Fallback)
                       │
                       ▼
 Life Context Database (contexts.json / products.json)
                       │
                       ▼
 Experience Generator (Layout Header & Product Groups)
                       │
                       ▼
 React Frontend (Interactive Simulator Dashboard)
```

---

## 5-Step Implementation Plan

### Step 1: User Behaviour Specification
Define and structure the user behavior input payload as specified in `architecture.md`.
* **Output File**: [users.json](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/data/users.json)
* **Structure**: Each profile includes `searches` (history of strings), `purchases` (history of products bought), and `views` (recent clicks).
* **Mock Profiles**: Include a minimum of 5 default profiles matching contexts such as *Traveller*, *Pet Parent*, *Fitness Journey*, *Student*, and *New Parent*.

### Step 2: AI Context Engine Development
Build the intelligence service responsible for inferring what the user is trying to accomplish.
* **Prompt Template**: Define system instructions in [context_prompt.md](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/prompts/context_prompt.md) instructing the LLM to output a JSON object containing:
  - `context`: Classification matching one of the 10 supported contexts.
  - `confidence`: Numeric probability score between 0.0 and 1.0.
  - `reason`: Friendly, natural language explanation detailing the inferred cues.
* **Service Module**: Implement [context_engine.py](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/services/context_engine.py) to configure Gemini API client connections with a robust, zero-dependency token-matching fallback.

### Step 3: Life Context Database Integration
Define the relational mapping and mock inventory layer.
* **Context Schema**: Create [contexts.json](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/data/contexts.json) specifying jobs-to-be-done and their mapped categories for 10 contexts.
* **Product Catalog**: Create [products.json](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/data/products.json) containing mock items grouped into category structures (e.g. *Travel Accessories*, *Pet Food*, *Medicines & First Aid*).

### Step 4: Experience Generator & REST APIs
Integrate services into FastAPI endpoints.
* **Experience Logic**: Implement [experience_generator.py](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/services/experience_generator.py). It maps inferred contexts to dynamic headers and groups inventory by sub-themes.
* **FastAPI Backend**: Implement [main.py](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/backend/main.py) and [routes.py](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/backend/routes.py) exposing:
  - `POST /api/context` (Infers context from behavioral logs)
  - `POST /api/experience` (Generates the personalized homepage layout)
  - `GET /api/contexts` (Retrieves list of supported contexts)

### Step 5: React Frontend Dashboard
Create the interactive demo interface.
* **Layout**: Implement a dashboard in [App.tsx](file:///Users/gouravlp/Desktop/Nextleap%20Grad%20AI%20engine/frontend/src/App.tsx):
  - **Behavior Simulator**: Choose profiles or input custom searches, purchases, and views.
  - **AI Explainability Panel**: Display confidence gauges and reasoning quotes.
  - **Contextual Feed**: Render dynamic banners and grids of matching products.

---

## Verification Plan

### Automated Testing
Run the backend pytest suite:
```bash
pytest backend/test_backend.py
```

### Manual Validation
1. Choose "Rahul (Travelling Soon)" profile.
2. Verify that the inferred context is "Traveller" and confidence is high.
3. Check if the feed re-organizes around "Ready for your next journey?" showing travel accessories, first aid, and snack items.
