import pandas as pd
import pickle
from arango import ArangoClient

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("tokopedia_clean.csv")

with open("tokopedia_embeddings.pkl", "rb") as f:
    embeddings = pickle.load(f)

# Ambil 10.000 data pertama
df = df.iloc[:10000].reset_index(drop=True)
embeddings = embeddings[:10000]

# Validasi
assert len(df) == len(embeddings), "Jumlah data dan embedding tidak sama!"

# =========================
# CONNECT ARANGODB
# =========================
client = ArangoClient(hosts="http://localhost:8529")

db = client.db(
    "tokopedia_db",
    username="root",
    password="admin123"
)

collection = db.collection("reviews")

# =========================
# IMPORT DATA
# =========================
batch = []
batch_size = 100

for idx, row in df.iterrows():

    doc = {
        "_key": str(idx),
        "review_id": str(row["review_id"]),
        "review_text": str(row["review_text"]),
        "product_category": str(row["product_category"]),
        "rating": int(row["rating"]),
        "sentiment_label": str(row["sentiment_label"]),
        "embedding": embeddings[idx].tolist()
    }

    batch.append(doc)

    if len(batch) >= batch_size:
        collection.import_bulk(batch)
        print(f"Inserted: {len(batch)}")
        batch = []

# Insert sisa data
if batch:
    collection.import_bulk(batch)
    print(f"Inserted: {len(batch)}")

print("SELESAI")
print("Total data:", collection.count())