from arango import ArangoClient

client = ArangoClient(hosts="http://localhost:8529")

db = client.db(
    "tokopedia_db",
    username="root",
    password="admin123"
)

collection = db.collection("reviews")

index = collection.add_index({
    "type": "vector",
    "name": "embedding_vector_index",
    "fields": ["embedding"],
    "params": {
        "dimension": 768,
        "metric": "cosine",
        "nLists": 100
    }
})

print(index)