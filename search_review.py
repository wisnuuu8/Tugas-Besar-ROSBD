from sentence_transformers import SentenceTransformer
from arango import ArangoClient

# ==========================
# Load model E5
# ==========================
model = SentenceTransformer(
    "intfloat/multilingual-e5-base"
)

# ==========================
# Query
# ==========================
query_text = input("Masukkan query: ")

query_vector = model.encode(
    f"query: {query_text}",
    convert_to_numpy=True
)

print("Dimensi query:", len(query_vector))

query_vector = query_vector.tolist()

# ==========================
# Connect ArangoDB
# ==========================
client = ArangoClient(
    hosts="http://localhost:8529"
)

db = client.db(
    "tokopedia_db",
    username="root",
    password="admin123"
)

# ==========================
# Vector Search
# ==========================
aql = """
FOR doc IN reviews
LET score = APPROX_NEAR_COSINE(
    doc.embedding,
    @queryVector
)
SORT score DESC
LIMIT 5

RETURN {
    score: score,
    review_id: doc.review_id,
    review_text: doc.review_text,
    category: doc.product_category,
    rating: doc.rating,
    sentiment: doc.sentiment_label
}
"""

cursor = db.aql.execute(
    aql,
    bind_vars={
        "queryVector": query_vector
    }
)

# ==========================
# Print Result
# ==========================
for i, doc in enumerate(cursor, start=1):

    print("\n" + "=" * 80)
    print(f"HASIL {i}")
    print("=" * 80)

    print("Score      :", round(doc["score"], 4))
    print("Review ID  :", doc["review_id"])
    print("Kategori   :", doc["category"])
    print("Rating     :", doc["rating"])
    print("Sentiment  :", doc["sentiment"])
    print("Review     :")
    print(doc["review_text"])