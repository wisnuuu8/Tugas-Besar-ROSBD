from arango import ArangoClient

client = ArangoClient(
    hosts="http://localhost:8529"
)

sys_db = client.db(
    "_system",
    username="root",
    password="admin123"
)

if not sys_db.has_database("tokopedia_db"):
    sys_db.create_database("tokopedia_db")
    print("Database dibuat")
else:
    print("Database sudah ada")