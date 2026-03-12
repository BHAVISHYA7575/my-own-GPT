# TOKENIZER 
#x = "OM NAMAY SHIVAYH"
with open('shakespeare.txt', 'r') as f:
    x = f.read()
vocab_dictionary = {}
counter = 0 

for character in x:
    if character not in vocab_dictionary:
        vocab_dictionary[character] = counter
        counter = counter + 1

print(vocab_dictionary)

# ENOCDER

encoded = []

for character in x:
    number = vocab_dictionary[character]
    encoded.append(number)

print(encoded)

reverse_vocab = {}
for character in vocab_dictionary:
  reverse_vocab[vocab_dictionary[character]] = character
print(reverse_vocab)

# DECODER 

decoded = []
for number in encoded:
  character = reverse_vocab[number]
  decoded.append(character)

print(decoded)