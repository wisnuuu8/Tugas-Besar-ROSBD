from arango import ArangoClient

client = ArangoClient(
    hosts="http://localhost:8529"
)

db = client.db(
    "tokopedia_db",
    username="root",
    password="admin123"
)

if not db.has_collection("reviews"):
    db.create_collection("reviews")
    print("Collection dibuat")
else:
    print("Collection sudah ada")