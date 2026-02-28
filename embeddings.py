# embeddings 
# each token is converted into a vector of numbers. This is done by creating an embedding table that maps each token to a vector of numbers. The embedding table is created randomly for this example, but in a real implementation, it would be trained on a large corpus of text data to capture the semantic relationships between tokens.


import random
encoded = [0,1,2,2,3]

embedding_table ={
    0: [random.uniform(0,1), random.uniform(0,1), random.uniform(0,1)],
    1: [random.uniform(0,1), random.uniform(0,1), random.uniform(0,1)],
    2: [random.uniform(0,1), random.uniform(0,1), random.uniform(0,1)],
    3: [random.uniform(0,1), random.uniform(0,1), random.uniform(0,1)]
} 

embedding_matrix = []
for token in encoded:
   vector = embedding_table[token]
   embedding_matrix.append(vector)

print(embedding_matrix)

# after this we will do the positonal encoding 
# done because we had to become more specific about the position of the token in the sentence. This is done by adding a positional encoding to the embedding vector of each token. The positional encoding is a vector that encodes the position of the token in the sentence. This allows the model to capture the order of the tokens in the sentence, which is important for understanding the meaning of the sentence.