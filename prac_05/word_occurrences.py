"""
Word Occurrences
Estimate: 40 minutes
Actual: 45 minutes
"""

word_to_count = {}

text = input("Text: ").lower()
for word in text.split():
    if word in word_to_count:
        word_to_count[word] += 1
    else:
        word_to_count.update({word: 1})

for key, value in sorted(word_to_count.items()):
    print(f"{key:{len(max(word_to_count.keys(), key=len)) + 1}}: {value}")
