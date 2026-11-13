# take 2 words from the user and find common letters in it

word1, word2 = map(str, input("Enter 2 words: ").split())

print(set(word1) & set(word2))