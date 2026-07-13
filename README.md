# Shopify Copy Assistant

![Copy preview](screenshots/copy-preview.png)

FastAPI demo that drafts Shopify-ready product descriptions from structured inputs. Uses template-based generation—no OpenAI or Shopify API key required.

**Stack:** Python, FastAPI

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 5080
```

Open http://localhost:5080 for the interactive preview.

## API

```bash
curl -X POST http://localhost:5080/draft ^
  -H "Content-Type: application/json" ^
  -d "{\"title\":\"Ocean Mist Candle\",\"category\":\"home fragrance\",\"material\":\"soy wax\",\"price_usd\":24.0,\"tags\":[\"gift\",\"relaxation\"],\"tone\":\"premium\"}"
```

## Customization

Adjust tone presets and bullet templates in `app/copywriter.py`. Swap in a hosted LLM later by replacing `draft_copy()` while keeping the same request/response shape.
