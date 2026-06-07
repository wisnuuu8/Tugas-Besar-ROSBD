from arango import ArangoClient

client = ArangoClient(hosts="http://localhost:8529")

sys_db = client.db(
    "_system",
    username="root",
    password="admin123"
)

print(sys_db.databases())