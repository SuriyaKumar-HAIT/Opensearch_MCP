from opensearchpy import OpenSearch
import os

import time

OPENSEARCH_NODE = os.environ.get("OPENSEARCH_NODE", "http://localhost:9200")

def get_client():
    retries = 30
    for i in range(retries):
        try:
            client = OpenSearch(
                hosts=[OPENSEARCH_NODE],
                http_compress=True,
                use_ssl=False,
                verify_certs=False,
                ssl_assert_hostname=False,
                ssl_show_warn=False
            )
            if client.ping():
                print("Connected to OpenSearch!")
                return client
        except Exception:
            pass
        print(f"Waiting for OpenSearch... ({i+1}/{retries})")
        time.sleep(2)
    raise Exception("Could not connect to OpenSearch")

client = get_client()

index_name = "products"

import random

# Sample Data Generators
categories = ["Electronics", "Furniture", "Accessories", "Apparel", "Home & Kitchen", "Books", "Toys"]
adjectives = ["Wireless", "Ergonomic", "Stainless Steel", "Gaming", "Noise-Cancelling", "Vintage", "Smart", "Portable", "Heavy-Duty", "Eco-Friendly"]
nouns = ["Headphones", "Chair", "Water Bottle", "Keyboard", "Monitor", "Desk", "Lamp", "Backpack", "Shoes", "Speaker", "Thermostat", "Blender"]
descriptions = [
    "High quality build with premium materials.",
    "Perfect for daily use and travel.",
    "Top-rated by customers for durability.",
    "Comes with a 2-year warranty.",
    "Energy efficient and eco-friendly design.",
    "Available in multiple colors and sizes."
]

def generate_random_product(i):
    cat = random.choice(categories)
    adj = random.choice(adjectives)
    noun = random.choice(nouns)
    title = f"{adj} {noun}"
    price = round(random.uniform(10.0, 999.99), 2)
    desc = f"{random.choice(descriptions)} Great for {cat.lower()} enthusiasts."
    
    return {
        "title": title,
        "category": cat,
        "price": price,
        "description": desc
    }

def main():
    # 1. Create Index if not exists
    if not client.indices.exists(index=index_name):
        client.indices.create(index=index_name)
        print(f"Created index: {index_name}")

    # 2. Ingest Data
    print("Generating and indexing 100 documents...")
    for i in range(100):
        doc = generate_random_product(i)
        client.index(index=index_name, body=doc, id=i+1, refresh=True)
        if (i+1) % 10 == 0:
            print(f"Indexed {i+1} documents...")

    print("\nData Ingestion Complete! 100 documents added.")

if __name__ == "__main__":
    main()
