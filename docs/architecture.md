# Architecture

## Project Overview

The Life Context Intelligence Platform is an AI-powered personalization system designed to help Blinkit become a user's preferred shopping destination for a wider range of life needs.

Instead of recommending products based on previous purchases, the platform continuously infers the user's current life context from behavioural signals and generates contextual shopping experiences.

The project is intentionally designed as an MVP.

The objective is to demonstrate the intelligence layer rather than building a production-ready Blinkit clone.

---

# High Level Architecture

```
                 User Behaviour
                       │
                       ▼
              AI Context Engine
                       │
                       ▼
           Life Context Database
                       │
                       ▼
           Experience Generator
                       │
                       ▼
                  React Frontend
```

---

# Components

## 1. User Behaviour Layer

The system receives behavioural information about a user.

Since this is an MVP, this information will be mocked.

Example

- Searches
- Previous purchases
- Browsing history
- Recently viewed products
- Cart items

Example JSON

```json
{
  "searches":[
      "protein powder",
      "gym gloves"
  ],

  "purchases":[
      "oats",
      "peanut butter"
  ]
}
```

---

## 2. AI Context Engine

This is the core of the project.

Responsibilities

- analyse behaviour
- infer life context
- assign confidence score
- explain reasoning

Example output

```json
{
  "context":"Fitness Journey",

  "confidence":0.91,

  "reason":
  "User recently searched for whey protein,
   gym gloves and purchased oats."
}
```

---

## 3. Life Context Database

Stores

- contexts
- jobs
- categories
- products

Example

Fitness Journey

↓

Healthy Lifestyle

↓

Supplements

↓

Products

This can simply be stored as JSON.

No graph database is required.

---

## 4. Experience Generator

Uses the detected context and generates a personalized shopping experience.

Example

Instead of

Recommended Products

↓

Generate

```
Everything for your Fitness Journey

Protein

Healthy Snacks

Hydration

Recovery
```

The objective is to organize products around jobs rather than categories.

---

## 5. Frontend

A minimal React application.

Pages

Home

↓

Context Card

↓

Personalized Experience

↓

Explanation Panel

The focus is functionality.

Not UI polish.

---

# Suggested Tech Stack

Frontend

- React
- TailwindCSS

Backend

- Python
- FastAPI

AI

- Gemini API

Storage

- JSON
- SQLite

---

# Folder Structure

```
project/

frontend/

backend/

data/

contexts.json

products.json

prompts/

services/

context_engine.py

experience_generator.py

routes/

main.py
```

---

# Backend Services

Context Service

↓

Receives behavioural data

↓

Calls Gemini

↓

Returns inferred context

Experience Service

↓

Receives context

↓

Loads matching products

↓

Generates shopping experience

---

# API Endpoints

POST

/api/context

Returns

Detected context

POST

/api/experience

Returns

Personalized homepage

GET

/api/contexts

Returns

Supported life contexts

---

# MVP Scope

Support approximately

10 life contexts

including

- Traveller
- Pet Parent
- Student
- Professional
- Home Cook
- Fitness Journey
- Host
- New Parent
- Recently Moved
- Festival Shopper

Mock behaviour only.

No Blinkit integration.

---

# Future Scope

Future versions may include

- live user events
- push notifications
- CRM integration
- recommendation ranking
- multiple simultaneous contexts
- context history