from __future__ import annotations

import logging
from typing import Any

from utils.data_loader import load_contexts, load_json
from utils.paths import get_data_path

logger = logging.getLogger(__name__)

CATEGORY_TO_JOB = {
    # Traveller
    ("traveller", "Travel Accessories"): "Prepare travel essentials",
    ("traveller", "Personal Care"): "Prepare travel essentials",
    ("traveller", "Snacks & Munchies"): "Pack quick snacks and hydration",
    ("traveller", "Medicines & First Aid"): "Prepare first-aid and wellness kit",

    # Pet Parent
    ("pet_parent", "Pet Food"): "Stock up on pet food and treats",
    ("pet_parent", "Pet Grooming"): "Maintain pet hygiene and grooming",
    ("pet_parent", "Pet Toys & Accessories"): "Purchase pet play toys",

    # Fitness Journey
    ("fitness_journey", "Fitness Gear"): "Gym workout preparation",
    ("fitness_journey", "Organic & Healthy Foods"): "Healthy snack and supplement intake",
    ("fitness_journey", "Health & Supplements"): "Post-workout recovery",

    # Student
    ("student", "Energy Drinks & Coffee"): "Late-night study fuel",
    ("student", "Stationery & Office"): "Stationery and organization",
    ("student", "Instant & Frozen Foods"): "Quick easy-to-cook meals",

    # New Parent
    ("new_parent", "Baby Food"): "Baby feeding and nutrition",
    ("new_parent", "Diapers & Wipes"): "Diapering and hygiene",
    ("new_parent", "Baby Care & Hygiene"): "Baby skin and health care",

    # Working Professional
    ("working_professional", "Ready-to-Eat Meals"): "Quick office meals and snacks",
    ("working_professional", "Energy Drinks & Coffee"): "Stay energized through the workday",
    ("working_professional", "Personal Care"): "Maintain personal care on the go",

    # Home Cook
    ("home_cook", "Cooking Essentials"): "Stock pantry staples",
    ("home_cook", "Fresh Produce"): "Buy fresh ingredients",
    ("home_cook", "Spices & Condiments"): "Upgrade cooking tools and spices",

    # Host
    ("host", "Party Snacks & Beverages"): "Stock party snacks and beverages",
    ("host", "Home Entertaining"): "Prepare serving essentials",
    ("host", "Cleaning & Freshness"): "Create a welcoming atmosphere",

    # Recently Moved
    ("recently_moved", "Kitchen Essentials"): "Set up basic kitchen supplies",
    ("recently_moved", "Cleaning Supplies"): "Organize and clean the new space",
    ("recently_moved", "Home Organization"): "Restock everyday household essentials",

    # Festival Shopper
    ("festival_shopper", "Festive Sweets & Snacks"): "Buy sweets and festive treats",
    ("festival_shopper", "Festive Decor"): "Decorate the home",
    ("festival_shopper", "Gifting"): "Pick gifts and greeting essentials",
}

CONTEXT_HEADERS = {
    "traveller": {
        "headline": "Planning a Weekend Trip?",
        "subtitle": "Get travel-sized packs, universal adapters, and quick travel snacks delivered in minutes."
    },
    "pet_parent": {
        "headline": "Everything Your Pet Needs",
        "subtitle": "Treat your furry friend to premium kibble, grooming essentials, and interactive toys."
    },
    "fitness_journey": {
        "headline": "Everything for Your Fitness Journey",
        "subtitle": "Fuel your active lifestyle with high-quality protein, clean snacks, and recovery essentials."
    },
    "student": {
        "headline": "Late-Night Study Session?",
        "subtitle": "Stay focused with writing pads, quick-cook noodles, and high-energy drinks."
    },
    "new_parent": {
        "headline": "Everything for Your Baby's Care",
        "subtitle": "Gentle baby wipes, milk formula, and skin care essentials delivered to your doorstep."
    },
    "working_professional": {
        "headline": "Crushing a Busy Work Week?",
        "subtitle": "Stay productive with quick microwaveable meals, office coffee, and personal care essentials."
    },
    "home_cook": {
        "headline": "Cooking Something Special at Home?",
        "subtitle": "Stock up on fresh organic vegetables, pantry staples, and aromatic spices."
    },
    "host": {
        "headline": "Hosting Friends this Weekend?",
        "subtitle": "Get party snacks, serving supplies, and quick cleaning essentials in 10 minutes."
    },
    "recently_moved": {
        "headline": "Settling into Your New Home?",
        "subtitle": "Organize your kitchen, clean your space, and restock daily household supplies."
    },
    "festival_shopper": {
        "headline": "Getting Ready for Festive Celebrations?",
        "subtitle": "Celebrate with traditional sweets, beautiful diya lamps, and premium gift sets."
    }
}

class ExperienceGenerator:
    def __init__(
        self,
        contexts: list[dict[str, Any]] | None = None,
        products: list[dict[str, Any]] | None = None,
    ) -> None:
        self.contexts = contexts or load_contexts()
        self.products = products or load_json(get_data_path("products.json"))
        self._context_by_id = {c["id"]: c for c in self.contexts}
        self._context_by_name = {c["name"]: c for c in self.contexts}

    def generate_experience(self, context_name: str) -> dict[str, Any]:
        context = self._context_by_name.get(context_name)
        if not context:
            context = self._context_by_id.get(context_name.lower().replace(" ", "_"))

        if not context:
            context = self.contexts[0]
            logger.warning("Context '%s' not found. Falling back to '%s'.", context_name, context["name"])

        context_id = context["id"]
        context_name_resolved = context["name"]

        header_info = CONTEXT_HEADERS.get(context_id, {
            "headline": f"Everything for your {context_name_resolved}",
            "subtitle": context.get("description", "")
        })

        jobs = context.get("jobs", [])
        job_to_products = {job: [] for job in jobs}
        allowed_categories = set(context.get("categories", []))

        for product in self.products:
            prod_category = product.get("category")
            if prod_category in allowed_categories:
                job_name = CATEGORY_TO_JOB.get((context_id, prod_category))
                if job_name and job_name in job_to_products:
                    job_to_products[job_name].append(product)
                else:
                    if jobs:
                        job_to_products[jobs[0]].append(product)

        layout = []
        for job in jobs:
            prods = job_to_products[job]
            if prods:
                layout.append({
                    "job": job,
                    "products": prods
                })

        return {
            "context": context_name_resolved,
            "context_id": context_id,
            "headline": header_info["headline"],
            "subtitle": header_info["subtitle"],
            "layout": layout
        }
