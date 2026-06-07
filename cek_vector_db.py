from arango import ArangoClient

client = ArangoClient(hosts="http://localhost:8529")

db = client.db(
    "tokopedia_db",
    username="root",
    password="admin123"
)

doc = db.collection("reviews").get("0")

print("Panjang vector:", len(doc["embedding"]))