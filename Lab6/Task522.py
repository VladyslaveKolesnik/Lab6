word = input()

letter_counts = {letter: word.count(letter) for letter in set(word)}

for key, value in letter_counts.items():
    print(key, value)