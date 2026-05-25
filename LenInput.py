user_input = input("Type a sentence and I will give the length of each word - \n\n")
words = user_input.split()
counter = lambda n : len(n)
word_counter = map(counter, words)
word_counter = list(word_counter)
#print(word_counter)
n = 0
return_dictionary = {}
for word in words:
    count = word_counter[n]
    return_dictionary[word] = count
    n += 1
print(return_dictionary)
