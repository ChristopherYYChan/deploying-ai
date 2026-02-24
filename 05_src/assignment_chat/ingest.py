#This script reads the hk_food.csv and stores it in a persistent folder called `./chroma_db`.

import pandas as pd
import chromadb
from chromadb.utils import embedding_functions
# 1. Setup ChromaDB Persistent Client

client = chromadb.PersistentClient(path="./chroma_db")

# 2. Use a standard embedding function
emb_fn = embedding_functions.DefaultEmbeddingFunction()

# 3. Create or Get the collection
collection = client.get_or_create_collection(
    name="hk_food_guide", 
    embedding_function=emb_fn
)
# 4. Load the CSV file
df = pd.read_csv("hk_food.csv")

# 5. Add to collection
# 'Description' for the semantic search content
collection.add(
    documents=df["description"].tolist(),
    metadatas=[{"name": n, "cat": c} for n, c in zip(df["dish_name"], df["category"])],
    ids=[str(i) for i in range(len(df))]
)

print("Data ingested successfully into ./chroma_db")

#2. The Search Function (In the `app.py`)

def semantic_food_search(query):
    # Re-connect to the same persistent path
    client = chromadb.PersistentClient(path="./chroma_db")
    collection = client.get_collection(name="hk_food_guide")
    # Perform the search
    results = collection.query(
        query_texts=[query],
        n_results=1
    )
    # Extract the matched dish and metadata
    if results['documents']:
        matched_text = results['documents'][0][0]
        meta = results['metadatas'][0][0]
        return f"Found a match: {meta['name']} ({meta['cat']}) - {matched_text}"
    return "Sorry nothing found in the menu."
