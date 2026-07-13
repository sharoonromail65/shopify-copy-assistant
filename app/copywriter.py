"""Template-based Shopify product copy generator (no external API required)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ProductInput:
    title: str
    category: str
    material: str
    price_usd: float
    tags: list[str]
    tone: str = "friendly"


TONE_INTROS = {
    "friendly": "Meet {title} — a {category} piece designed for everyday use.",
    "premium": "Introducing {title}, a refined {category} crafted for discerning shoppers.",
    "playful": "Say hello to {title}! Your new favorite {category} is here.",
}

BULLET_TEMPLATES = [
    "Made from {material} for lasting quality",
    "Priced at ${price:.2f} with free shipping over $50",
    "Perfect for {tag_use} and daily routines",
    "Easy care — wipe clean or machine wash cold",
]


def _tag_phrase(tags: list[str]) -> str:
    if not tags:
        return "versatile styling"
    return tags[0].replace("-", " ")


def draft_copy(product: ProductInput) -> dict[str, str | list[str]]:
    intro = TONE_INTROS.get(product.tone, TONE_INTROS["friendly"]).format(
        title=product.title,
        category=product.category,
    )
    tag_use = _tag_phrase(product.tags)
    bullets = [
        tpl.format(material=product.material, price=product.price_usd, tag_use=tag_use)
        for tpl in BULLET_TEMPLATES
    ]
    body = (
        f"{intro} Built with {product.material}, it balances comfort and durability. "
        f"Whether you are shopping for {tag_use} or gifting something thoughtful, "
        f"{product.title} delivers value at ${product.price_usd:.2f}."
    )
    seo_title = f"{product.title} | {product.category.title()} — Shop Now"
    meta = (
        f"Buy {product.title} online. {product.category.title()} in {product.material}. "
        f"Tags: {', '.join(product.tags) if product.tags else 'essentials'}."
    )
    return {
        "headline": product.title,
        "short_description": intro,
        "body": body,
        "bullet_points": bullets,
        "seo_title": seo_title,
        "meta_description": meta[:160],
    }
