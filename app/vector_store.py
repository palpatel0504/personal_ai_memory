import faiss
import numpy as np
import pickle
import os

INDEX_PATH = "data/faiss.index"
MAP_PATH = "data/id_map.pkl"

dimension = 384

if os.path.exists(INDEX_PATH):
    index = faiss.read_index(INDEX_PATH)
    id_map = pickle.load(open(MAP_PATH, "rb"))
else:
    index = faiss.IndexFlatL2(dimension)
    id_map = []

def save():
    os.makedirs("data", exist_ok=True)
    faiss.write_index(index, INDEX_PATH)
    pickle.dump(id_map, open(MAP_PATH, "wb"))

def add_vector(vector, db_id):
    vector = np.array([vector]).astype("float32")
    index.add(vector)
    id_map.append(db_id)
    save()

def search_vector(query_vector, k=2):
    query_vector = np.array([query_vector]).astype("float32")
    distances, indices = index.search(query_vector, k)

    ids = []
    for i in indices[0]:
        if i < len(id_map):
            ids.append(id_map[i])
    return ids