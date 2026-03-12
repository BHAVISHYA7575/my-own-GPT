original = [1.8, 0.9, 1.6]
attention_output = [3.86, 2.57, 4.43]

residual = [0,0,0]
for i in range(len(original)):
    residual[i] = original[i] + attention_output[i]
print(residual)

result = 0 
for i in range(len(residual)):
    result = result + residual[i]
print(result)

mean = result / len(residual)
print(mean)

normalized = [0,0,0]
for i in range(len(residual)):
    normalized[i] = residual[i] - mean
print(normalized)

weights = [0.5, 0.3, 0.8] 
feedforward = []
for i in range(len(normalized)):
    feedforward.append(normalized[i] * weights[i])

print(feedforward)

for i in range (len(feedforward)):
   if feedforward[i] < 0 :
     feedforward[i] = 0

print(feedforward)


