from arango import ArangoClient

client = ArangoClient(hosts="http://localhost:8529")

db = client.db(
    "tokopedia_db",
    username="root",
    password="admin123"
)

collection = db.collection("reviews")

doc = {
    "_key": "test123456",
    "text": "testing"
}

try:
    collection.insert(doc, overwrite=True)
    print("INSERT BERHASIL")
except Exception as e:
    print("ERROR:")
    print(e)