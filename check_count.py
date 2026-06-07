from arango import ArangoClient

client = ArangoClient(hosts="http://localhost:8529")

db = client.db(
    "tokopedia_db",
    username="root",
    password="admin123"
)

collection = db.collection("reviews")

print(collection.count())