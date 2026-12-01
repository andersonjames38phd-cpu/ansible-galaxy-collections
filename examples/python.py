"""Ansible Galaxy Scraper - Python example.

pip install apify-client
export APIFY_TOKEN=your_token
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

# Every community collection
run = client.actor("Turboextract/ansible-galaxy-collections").call(run_input={
    "namespaces": [
        "community"
    ],
    "maxResults": 100
})

# Stream every item
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item.get("fqcn"), item.get("version"), item.get("downloads"))

# Or fetch one page of items
page = client.dataset(run["defaultDatasetId"]).list_items(limit=100)
print(f"{page.total} items in dataset")
