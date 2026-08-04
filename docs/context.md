# Blinkit AI Context Inference System

## Project Overview

This project builds an AI-powered personalization system for Blinkit.

Unlike traditional recommendation systems that suggest products similar to previous purchases, this system continuously analyzes user behaviour to infer the user's current shopping context and generates personalized shopping experiences around their current needs.

The objective is not to recommend more products.

The objective is to make Blinkit relevant whenever a new shopping need arises by understanding what the user is currently trying to accomplish.

This is an MVP intended to demonstrate the intelligence layer behind context-aware shopping.

The frontend should remain minimal while the backend and AI system demonstrate the core innovation.

---

# Business Context

Blinkit has become one of India's largest quick-commerce platforms.

Most users repeatedly purchase only a limited set of products such as

- Milk
- Eggs
- Bread
- Vegetables
- Snacks
- Household essentials

Shopping behaviour eventually becomes repetitive.

Whenever new shopping needs arise, users frequently choose

- Amazon
- D-Mart
- Reliance Smart
- Local Pharmacy
- Pet Stores
- Supermarkets

even though Blinkit often stocks the same products.

The issue is not product availability.

The issue is that Blinkit rarely enters the user's consideration set.

---

# Final Problem Statement

Enable Blinkit to become a user's default shopping destination for a wider range of life needs by increasing the likelihood that Blinkit enters their consideration set whenever those needs arise.

This project focuses on changing shopping behaviour instead of improving traditional recommendations.

---

# Research Summary

User interviews revealed several consistent observations.

## Observation 1

Users rarely browse Blinkit.

Most sessions begin with a predefined need.

Users either

- search directly

or

- reorder previously purchased items.

Very little cross-category exploration happens naturally.

---

## Observation 2

Many users simply don't know Blinkit already sells many products.

Common examples include

- Pet Care
- Baby Products
- Fitness Products
- Home Organization
- Travel Essentials
- Home Decor

The most common interview response was

"It never occurred to me that Blinkit sells this."

---

## Observation 3

Users mentally classify Blinkit as

- groceries
- quick refills
- urgent purchases

instead of

"a place where I buy everything."

---

## Observation 4

Pricing and assortment affect shopping behaviour.

Users often buy elsewhere because

- offline stores offer better bundle pricing
- Amazon has more variants
- local stores stock preferred pack sizes

These are business and supply-chain problems.

They are intentionally outside the scope of this project.

---

## Observation 5

Trust influences certain categories such as

- medicines
- cosmetics
- fresh produce

This project acknowledges trust but does not attempt to solve it directly.

---

# Product Philosophy

Users do not think in product categories.

Users think in situations and responsibilities.

Examples include

- I have a pet.
- I'm travelling.
- I became a parent.
- I'm hosting guests.
- I recently moved.
- I'm starting the gym.

Each situation naturally maps to multiple Blinkit categories.

The system therefore infers contexts instead of categories.

---

# Product Goal

Continuously understand the user's current shopping context using behavioural signals.

Generate personalized shopping experiences around that context.

Help Blinkit become a natural shopping choice for more everyday situations.

---

# High-Level Architecture

```
User Behaviour

↓

AI Context Engine

↓

Context Database

↓

Experience Generator

↓

Frontend
```

---

# User Behaviour

The MVP uses mocked user behaviour.

Example behavioural signals include

- Search history
- Purchase history
- Browsing history
- Recently viewed products
- Cart items
- Wishlist
- Reorder history

No real Blinkit integration is required.

---

# AI Context Engine

The AI Context Engine is the core component of the system.

Its responsibility is to infer what the user is currently trying to accomplish.

It should produce

- Context
- Confidence Score
- Reasoning

Example

```json
{
    "context":"Fitness Journey",

    "confidence":0.91,

    "reason":"User recently searched for whey protein and gym gloves while purchasing oats and peanut butter."
}
```

The AI performs inference only.

It does not rank products or perform recommendation filtering.

---

# Supported Contexts

The MVP should support approximately ten contexts.

Examples

- Traveller
- Pet Parent
- Fitness Journey
- Student
- Working Professional
- Home Cook
- Host
- Recently Moved
- New Parent
- Festival Shopper

The architecture should allow additional contexts to be added easily.

---

# Context Mapping

Each context maps to one or more shopping jobs.

Example

Traveller

↓

Prepare for Trip

↓

Travel Accessories

Medicines

Power Banks

Snacks

↓

Products

This mapping should be configurable using JSON.

---

# Experience Generator

After a context has been detected, generate a contextual shopping experience.

Instead of

"Recommended Products"

Generate

"Everything for Your Fitness Journey"

or

"Planning a Weekend Trip?"

or

"Everything Your New Puppy Might Need"

The goal is to organize products around user needs instead of categories.

---

# Frontend Requirements

Keep the frontend intentionally simple.

Suggested pages

- Home
- Context Dashboard
- Personalized Shopping Experience
- AI Explanation Panel

Focus on demonstrating the intelligence layer.

Do not recreate Blinkit's production UI.

---

# Backend Requirements

Preferred stack

Frontend

- React
- TailwindCSS

Backend

- FastAPI
- Python

AI

- Gemini API

Storage

- SQLite
- JSON

The backend should expose APIs for

- Infer Context
- Generate Experience
- Get Supported Contexts

---

# Explainability

Every AI decision must be explainable.

Each response should include

- Context
- Confidence Score
- Reasoning

The explanation should be visible on the frontend.

---

# Design Principles

Always infer context.

Never ask users to manually select interests.

Think in situations rather than categories.

Generate experiences rather than recommendations.

Keep the architecture modular.

Prioritize explainability.

---

# Design Constraints

Do NOT build

- Collaborative Filtering
- Product Recommendation Engine
- "People Also Bought"
- Similar Products
- User Interest Survey
- Push Notification System
- CRM Integration
- Marketing Campaign Generator

Build only

- Context Inference
- Experience Generation
- Explainable AI
- Modular Backend

---

# MVP Scope

Support

- 10 User Contexts
- Mock User Behaviour
- AI Context Inference
- Experience Generation
- Context Explanation

No authentication is required.

No real Blinkit APIs are required.

No production recommendation engine is required.

No real database is required beyond simple JSON or SQLite.

---

# Success Criteria

The MVP should successfully demonstrate that

1. User behaviour can be converted into meaningful shopping contexts.

2. The AI can explain why a context was inferred.

3. Shopping experiences become contextual instead of category-driven.

4. The architecture can be easily extended with new contexts in the future.

---

# Vision

This project is not building another recommendation engine.

It is building an AI-powered Context Inference System that understands what a user is trying to accomplish and reorganizes the shopping experience around those real-life situations instead of traditional product categories.