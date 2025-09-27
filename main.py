import re

with open('transcript.txt', 'r') as file:
    transcript = file.read()

# Count word frequency using a dictionary
word_counts = {}

# Split text into words, convert to lowercase, and remove punctuation
words = re.findall(r'\b[a-zA-Z]+\b', transcript.lower())

for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

# Print the word counts with visual bars, sorted by count descending
# Only show words that appear more than 3 times
for word, count in sorted(word_counts.items(), key=lambda x: x[1], reverse=True):
    if count > 3:
        bar = '#' * count
        print(f"{word} ({count}): {bar}")
