import pickle

with open("tokopedia_embeddings.pkl", "rb") as f:
    embeddings = pickle.load(f)

print("Jumlah embedding:", len(embeddings))
print("Dimensi:", len(embeddings[0]))