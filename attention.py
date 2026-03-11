
# vlaues for query key values 
query = [1.8, 0.9, 1.6]
keys = [
    [1.0, 0.0, 1.0],
    [0.0, 1.0, 0.0],
    [1.0, 1.0, 0.0]
]

values = [
    [0.5, 0.2, 0.8],
    [0.3, 0.9, 0.1],
    [0.7, 0.4, 0.6]
]

def dot_product(query, key):
    result = 0
    for i in range(len(query)):
        result = result + query[i] * key[i]
    return result

# scores loop — outside the function
scores = []
for key in keys:
    scores.append(dot_product(query, key))

print(scores)

# multiplying the score with values 
# a list for storing weighted values 
weighted_values = []
for i in range(len(values)):
    weighted = []
    for j in range(len(values[i])):
        weighted.append(scores[i] * values[i][j])
    weighted_values.append(weighted)
#printing the weighted values 
print(weighted_values)


# now we had three list spread 
# but we need a single list 
# we will add all the values corresponding to each position in the list 
# this will give me a single list

final_output = [0,0,0] 

for vector in weighted_values:
   for j in range (len(vector))  :  
        final_output[j] =  final_output[j] + vector[j]
print(final_output)