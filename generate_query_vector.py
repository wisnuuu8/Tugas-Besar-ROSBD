from sentence_transformers import SentenceTransformer
import json

model = SentenceTransformer(
    "intfloat/multilingual-e5-base"
)

query = "pengiriman cepat dan packing rapi"

vector = model.encode(
    f"query: {query}",
    convert_to_numpy=True
)

print(json.dumps(vector.tolist()))