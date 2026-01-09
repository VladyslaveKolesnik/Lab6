n = int(input())
counts = {}

for _ in range(n):
    line = input().split()
    for word in line:
        counts[word] = counts.get(word, 0) + 1

max_count = 0
result = ""

for word in sorted(counts.keys()):
    if counts[word] > max_count:
        max_count = counts[word]
        result = word

print(result)