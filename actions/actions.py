"""Custom Rasa actions backed by the local store database."""

import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Text

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

DATABASE = Path(__file__).resolve().parent.parent / "store_db.sqlite"


def fetch_one(query: str):
    with sqlite3.connect(DATABASE) as connection:
        return connection.execute(query).fetchone()


class StoreAction(Action):
    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        try:
            message = self.get_message()
        except sqlite3.Error:
            message = "The retail database is unavailable right now."
        dispatcher.utter_message(text=message)
        return []

    def get_message(self) -> str:
        raise NotImplementedError


class ActionRetrieveRevenue(StoreAction):
    def name(self) -> Text:
        return "action_retrieve_revenue"

    def get_message(self) -> str:
        row = fetch_one("SELECT revenue FROM daily_revenue WHERE date = date('now', '-1 day')")
        return f"Yesterday's revenue was {row[0]:,.0f} VND." if row else "No revenue data is available for yesterday."


class ActionRetrieveInventorySold(StoreAction):
    def name(self) -> Text:
        return "action_retrieve_inventory_sold"

    def get_message(self) -> str:
        row = fetch_one("SELECT COALESCE(SUM(quantity), 0) FROM sales WHERE date >= date('now', 'start of month')")
        return f"The store sold {row[0]} products this month."


class ActionRetrieveBestSellingProduct(StoreAction):
    def name(self) -> Text:
        return "action_retrieve_best_selling_product"

    def get_message(self) -> str:
        row = fetch_one("SELECT product_name, SUM(quantity) AS total FROM sales GROUP BY product_name ORDER BY total DESC LIMIT 1")
        return f"The best-selling product is {row[0]} with {row[1]} units." if row else "No sales data is available."
