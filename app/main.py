"""Shopify product copy assistant API."""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from app.copywriter import ProductInput, draft_copy

app = FastAPI(title="Shopify Copy Assistant", version="1.0.0")


class CopyRequest(BaseModel):
    title: str = "Cedar Trail Backpack"
    category: str = "outdoor gear"
    material: str = "recycled canvas"
    price_usd: float = Field(default=89.0, ge=0)
    tags: list[str] = Field(default_factory=lambda: ["commute", "weekend-hike"])
    tone: str = "friendly"


@app.get("/health")
def health():
    return {"status": "ok", "mode": "template"}


@app.post("/draft")
def create_draft(body: CopyRequest):
    product = ProductInput(
        title=body.title,
        category=body.category,
        material=body.material,
        price_usd=body.price_usd,
        tags=body.tags,
        tone=body.tone,
    )
    return draft_copy(product)


@app.get("/", response_class=HTMLResponse)
def preview():
    sample = CopyRequest()
    result = draft_copy(
        ProductInput(
            title=sample.title,
            category=sample.category,
            material=sample.material,
            price_usd=sample.price_usd,
            tags=sample.tags,
            tone=sample.tone,
        )
    )
    bullets = "".join(f"<li>{b}</li>" for b in result["bullet_points"])
    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Shopify Copy Assistant</title>
  <style>
    body {{ font-family: Georgia, serif; background: #fafafa; color: #1f2937; max-width: 720px; margin: 40px auto; padding: 0 20px; }}
    h1 {{ font-size: 1.6rem; }}
    .card {{ background: white; border: 1px solid #e5e7eb; border-radius: 10px; padding: 20px; margin-top: 16px; }}
    label {{ display: block; margin-top: 10px; font-size: 0.85rem; color: #6b7280; }}
    input, select {{ width: 100%; padding: 8px; margin-top: 4px; border: 1px solid #d1d5db; border-radius: 6px; }}
    button {{ margin-top: 14px; background: #059669; color: white; border: 0; padding: 10px 16px; border-radius: 8px; cursor: pointer; }}
    ul {{ padding-left: 20px; }}
    .meta {{ font-size: 0.9rem; color: #4b5563; }}
  </style>
</head>
<body>
  <h1>Shopify Copy Assistant</h1>
  <p>Template-based product copy drafts — no API key required.</p>
  <div class="card">
    <label>Product title<input id="title" value="{sample.title}" /></label>
    <label>Category<input id="category" value="{sample.category}" /></label>
    <label>Material<input id="material" value="{sample.material}" /></label>
    <label>Price (USD)<input id="price" type="number" value="{sample.price_usd}" /></label>
    <label>Tone
      <select id="tone">
        <option value="friendly">Friendly</option>
        <option value="premium">Premium</option>
        <option value="playful">Playful</option>
      </select>
    </label>
    <button onclick="generate()">Generate copy</button>
  </div>
  <div id="out" class="card">
    <h2>{result["headline"]}</h2>
    <p>{result["short_description"]}</p>
    <p>{result["body"]}</p>
    <ul>{bullets}</ul>
    <p class="meta"><strong>SEO title:</strong> {result["seo_title"]}</p>
    <p class="meta"><strong>Meta:</strong> {result["meta_description"]}</p>
  </div>
  <script>
    async function generate() {{
      const body = {{
        title: document.getElementById('title').value,
        category: document.getElementById('category').value,
        material: document.getElementById('material').value,
        price_usd: parseFloat(document.getElementById('price').value),
        tags: ['shop', 'new-arrival'],
        tone: document.getElementById('tone').value
      }};
      const res = await fetch('/draft', {{
        method: 'POST',
        headers: {{ 'Content-Type': 'application/json' }},
        body: JSON.stringify(body)
      }});
      const data = await res.json();
      document.getElementById('out').innerHTML =
        '<h2>' + data.headline + '</h2>' +
        '<p>' + data.short_description + '</p>' +
        '<p>' + data.body + '</p>' +
        '<ul>' + data.bullet_points.map(b => '<li>' + b + '</li>').join('') + '</ul>' +
        '<p class="meta"><strong>SEO title:</strong> ' + data.seo_title + '</p>' +
        '<p class="meta"><strong>Meta:</strong> ' + data.meta_description + '</p>';
    }}
  </script>
</body>
</html>
"""
