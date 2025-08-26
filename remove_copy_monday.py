"""
Plan:
- Get the list of all item ids
- for each item id, do mutation 
"""

import os
import sys
from tarfile import HeaderError
import time
import argparse
from typing import Dict, Any, Generator, List, Optional, Tuple

import requests
from dotenv import load_dotenv


API_URL = "https://api.monday.com/v2"
# Configuration
BOARD_ID = "9793140891"
API_TOKEN = "YOUR_API_TOKEN_HERE"
PAGE_LIMIT = 500




def load_api_key() -> str:
    load_dotenv()
    api_key = os.getenv("MONDAY_API_KEY")
    if not api_key:
        raise RuntimeError("MONDAY_API_KEY is not set. Add it to your environment or .env file.")
    return api_key



def fetch_invoice_board_items(board_id, max_records=None):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {load_api_key()}"
    }

    query = """
   query GetBoardItems($board_id: [ID!]!, $limit: Int!, $cursor: String) {
      boards(ids: $board_id) {
        items_page(limit: $limit, cursor: $cursor) {
          cursor
          items {
            id
            name
          }
        }
      }
    }
    """

    all_items = []
    cursor = None

    while True:
        variables = {
            "board_id": [board_id],
            "limit": PAGE_LIMIT,
            "cursor": cursor
        }

        response = requests.post(
            API_URL,
            json={"query": query, "variables": variables},
            headers=headers
            )
        data = response.json().get("data", {})
        items_page = data.get("boards", [{}])[0].get("items_page", {})
        items = items_page.get("items", [])


        if not items:
            break

        all_items.extend(items)
        if max_records and len(all_items) >= max_records:
            all_items = all_items[:max_records]
            break

        cursor = items_page.get("cursor")
        if not cursor:
            break
    return all_items

def update_invoice_board_items(item, board_id):
    """
    Update the name of an invoice board item by removing '(copy)' from the end.
    Prints status and response for verification.
    Uses json.dumps to stringify the column_value for the GraphQL mutation.
    """
    import json
    import re

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {load_api_key()}"
    }

    mutation = """
    mutation ($board_id: ID!, $item_id: ID!, $column_value: String!){
    change_simple_column_value (board_id: $board_id, item_id: $item_id, column_id: "name", value: $column_value) {
        id
    }
    }
    """

    original_name = item["name"]
    new_name = re.sub(r"\s*\(copy\)\s*$", "", original_name, flags=re.IGNORECASE).strip()

    # Use json.dumps to stringify the column_value
    print("new_name: ")
    print(new_name)
    column_value = new_name
    
    variables = {
        "item_id": item["id"],
        "board_id": board_id,
        "column_value": column_value
    }

    print(f"Updating item {item['id']} ('{original_name}') to '{new_name}'...")

    try:
        response = requests.post(
            API_URL,
            json={"query": mutation, "variables": variables},
            headers=headers
        )
        response.raise_for_status()
    except Exception as e:
        print(f"Request failed: {e}")
        return None

    try:
        data = response.json()
    except Exception as e:
        print(f"Failed to parse JSON response: {e}")
        return None

    if "errors" in data:
        print(f"GraphQL errors: {data['errors']}")
    else:
        print(f"Update successful. Response: {data}")

    return data



def main():
    # parser = argparse.ArgumentParser(description="Remove trailing ' (copy)' from monday.com item names")
    # parser.add_argument("--board", dest="board_name", default=os.getenv("MONDAY_BOARD_NAME", "Advanced Automations"), help="Board name to process")
    # parser.add_argument("--board-id", dest="board_id", type=int, default=(int(os.getenv("MONDAY_BOARD_ID")) if os.getenv("MONDAY_BOARD_ID") else None), help="Board id to process (overrides --board)")
    # parser.add_argument("--apply", action="store_true", help="Apply changes (otherwise dry-run)")
    # parser.add_argument("--rate", type=float, default=0.0, help="Sleep seconds between updates to be gentle on API")
    # args = parser.parse_args()

    api_key = load_api_key()
    
    board_id = "9793140891"
    board_label = f"id={board_id}"

    items = fetch_invoice_board_items(board_id, max_records=1000)
    
    # import json
    # with open("invoice_board_items.json", "w", encoding="utf-8") as f:
    #     json.dump(items, f, ensure_ascii=False, indent=2)

    for item in items:
        print("update called")
        updated_item = update_invoice_board_items(item, board_id)
        print(updated_item)
        print("\n")
    update_invoice_board_items(item, board_id=board_id)

        










if __name__ == "__main__":
    main()
