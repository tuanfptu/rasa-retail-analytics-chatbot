# Rasa Retail Analytics Chatbot

A Rasa assistant that answers operational retail questions by mapping Vietnamese utterances to intents and executing SQLite-backed custom actions.

## Supported intents

- Retrieve yesterday's revenue.
- Calculate the number of products sold this month.
- Identify the best-selling product.

## Components

- `data/nlu.yml` — intent examples.
- `data/stories.yml` — dialogue stories.
- `domain.yml` — intents, responses, and custom actions.
- `actions/actions.py` — defensive SQLite query layer.
- `endpoints.yml` — action-server configuration.
- `store_db.sqlite` — tiny demonstration database placeholder.

## Run

```bash
python -m venv .venv
pip install rasa rasa-sdk
rasa train
rasa run actions
# In another terminal:
rasa shell
```

The database must provide `daily_revenue(date, revenue)` and `sales(date, product_name, quantity)` tables. Custom actions return a friendly fallback when the database or requested rows are unavailable.

## Next steps

Expand NLU examples, add entity extraction and tests, migrate schema initialization into a script, and evaluate intent accuracy on a held-out Vietnamese test set.
