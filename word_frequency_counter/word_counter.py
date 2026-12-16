import string
try:
    with open("sample.txt", "r", encoding="utf-8") as file:
       text = file.read()
    if not text.strip():
        print("The file is empty!")
        exit()
except FileNotFoundError:
    print("File not found. Please make sure 'sample.txt' exists in the current directory.")
    exit()
cleaned_text = text.lower()
cleaned_text = cleaned_text.translate(str.maketrans("", "", string.punctuation))
words = cleaned_text.split()
if not words:
    print("No words found in the file.")
    exit()
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

total = sum(word_count.values())
print("Total number of words:", total)

sorted_words = sorted(
    word_count.items(),
    key=lambda item: item[1],
    reverse=True
)
print("===== SORTED WORD FREQUENCY =====")

for word, count in sorted_words:
    print(f"{word}: {count}")