# Project Rules

This document defines the engineering principles, architectural constraints and implementation guidelines for the project.

Every implementation decision should follow these rules unless explicitly overridden.

---

# Primary Goal

Build a clean, modular AI-powered MVP that demonstrates the concept of Context-Aware Shopping.

The goal is to demonstrate the intelligence layer.

NOT to recreate Blinkit's production application.

Always prioritize clarity, maintainability and explainability over unnecessary complexity.

---

# Engineering Philosophy

Write software as if it will later evolve into a production system.

Avoid hacks.

Avoid unnecessary abstractions.

Prefer simple, readable code.

Every module should have a single responsibility.

---

# Architecture Principles

Follow a layered architecture.

```
Frontend

↓

API Layer

↓

Business Logic

↓

AI Services

↓

Data Layer
```

Never mix AI logic directly inside API routes.

Never place business logic inside React components.

Keep all layers independent.

---

# Tech Stack

Frontend

- React
- TypeScript
- TailwindCSS
- Vite

Backend

- Python
- FastAPI

AI

- Gemini API

Database

- SQLite

Mock Data

- JSON files

No external databases are required.

---

# Project Structure

```
project/

frontend/

backend/

docs/

data/

contexts.json

products.json

users.json

services/

context_engine.py

experience_generator.py

routes/

models/

utils/

prompts/

README.md
```

The folder structure should remain clean and modular.

---

# AI Principles

The AI should only perform

- Context Inference
- Reasoning
- Experience Generation

The AI should never

- Recommend similar products
- Perform collaborative filtering
- Predict purchases
- Rank products using popularity

The AI should think in user situations rather than categories.

---

# Explainability

Every AI response must include

- Context
- Confidence Score
- Reasoning

Never return context without an explanation.

The explanation should be understandable by a normal user.

Example

Fitness Journey

Confidence

92%

Reason

Recent searches include whey protein and gym gloves while recent purchases include oats and peanut butter.

---

# Backend Principles

Keep every API route thin.

Routes should only

- validate requests
- call services
- return responses

Business logic belongs inside service classes.

Example

Bad

```
Route

↓

LLM Prompt

↓

Parsing

↓

JSON

```

Good

```
Route

↓

ContextService

↓

Gemini

↓

Response

```

---

# Frontend Principles

The frontend exists only to demonstrate the AI.

Keep it simple.

Avoid animations unless they improve usability.

Prefer functional components.

Use reusable UI components.

Do not spend excessive effort replicating Blinkit's design.

---

# UI Principles

The interface should feel

- clean
- modern
- minimal
- readable

The AI explanation should always remain visible.

The user should understand why a context was detected.

---

# Mock Data

All user behaviour should be mocked.

Example

```
Search History

Purchase History

Browsing History

Recently Viewed

Wishlist

Cart
```

No authentication is required.

No user login is required.

---

# APIs

Prefer REST APIs.

Example

```
POST

/api/context

POST

/api/experience

GET

/api/contexts
```

Always return JSON.

---

# Error Handling

Never expose internal exceptions.

Return meaningful error messages.

Example

Bad

```
500 Error
```

Good

```
Unable to infer user context.

Please verify the supplied behavioural data.
```

---

# Logging

Log only important events.

Example

- Context inferred
- Experience generated
- AI request completed

Avoid excessive logging.

---

# Prompt Engineering

Store prompts separately.

Never hardcode prompts inside Python code.

Suggested folder

```
prompts/

context_prompt.md

experience_prompt.md
```

Prompts should be editable without changing backend logic.

---

# Configuration

Store all secrets inside

```
.env
```

Example

```
GEMINI_API_KEY=

PORT=

HOST=
```

Never hardcode API keys.

---

# Coding Standards

Use meaningful variable names.

Write small functions.

Avoid duplicate logic.

Keep classes focused.

Prefer composition over inheritance.

Comment only where necessary.

Self-explanatory code is preferred.

---

# Performance

Performance is not the priority.

Readability is.

Do not prematurely optimize.

The project should remain simple enough for demonstration purposes.

---

# Extensibility

The system should make it easy to add

- new contexts
- new products
- new jobs
- new experiences

without changing the architecture.

Adding a new context should ideally require only

1.

Updating

contexts.json

2.

Updating

products.json

No backend code should require modification.

---

# Security

No authentication required.

No authorization required.

No user accounts required.

Treat all behavioural data as mocked.

---

# Things NOT To Build

Do NOT build

- Authentication
- Payments
- Checkout
- Cart
- Inventory Management
- Product Recommendation Engine
- Collaborative Filtering
- Push Notifications
- Marketing Campaign Manager
- Admin Dashboard
- Analytics Dashboard
- Real Blinkit APIs
- Production Database
- Redis
- Kafka
- Docker
- Kubernetes
- Microservices

Keep the MVP focused.

---

# Success Criteria

The finished project should demonstrate

✓ Behaviour → Context

↓

✓ Context → Experience

↓

✓ Explainable AI

↓

✓ Personalized Homepage

The intelligence layer is the product.

Everything else exists only to support it.

---

# Guiding Principle

Whenever there is uncertainty about implementation, ask:

"Does this help demonstrate AI-powered Context Inference?"

If the answer is no,

do not build it.

Always optimize for demonstrating the core idea instead of adding more features.