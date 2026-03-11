#POSITIONAL ENCODING 
# adding one extra vector to the embedding vecotr of each token. 


from embeddings import embedding_matrix

positional_vectors = []
for i in range(5):
    pos_vector = [i/10, i/10, i/10]
    positional_vectors.append(pos_vector)

#print(positional_vectors)

final_embeddings = []

for emb, pos in zip(embedding_matrix, positional_vectors):
    combined = []
    for i in range(len(emb)):
        combined.append(emb[i] + pos[i])
    final_embeddings.append(combined)

print(final_embeddings)


