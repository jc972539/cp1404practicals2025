"""
Word Occurrences
Estimate: 40 minutes
Actual: 45 minutes
"""

word_to_count = {}

text = input("Text: ").lower()
words = text.split()
for word in words:
    if word in word_to_count:
        word_to_count[word] += 1
    else:
        word_to_count.update({word: 1})

sorted_word_to_count = dict(sorted(word_to_count.items()))
for key, value in sorted_word_to_count.items():
    print(f"{key:{len(max(word_to_count.keys(), key=len)) + 1}}: {value}")
