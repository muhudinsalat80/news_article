import re
from collections import Counter


# Read the article file
with open("news_article.txt", "r", encoding="utf-8") as file:
    article = file.read()

print("Article loaded successfully.\n")


# 1. Count Specific Word
def count_specific_word(text, search_word):

    if not text:
        return 0

    count = 0
    words = text.lower().split()

    for word in words:  # FOR LOOP
        if search_word.lower() in word:  # IF CONDITION
            count += 1

    return count


# 2. Identify Most Common Word
def identify_most_common_word(text):

    if not text:
        return None

    words = re.findall(r'\b\w+\b', text.lower())

    if not words:
        return None

    word_counts = Counter(words)

    most_common = word_counts.most_common(1)[0][0]

    return most_common


# 3. Calculate Average Word Length
def calculate_average_word_length(text):

    if not text:
        return 0

    words = re.findall(r'\b\w+\b', text)

    total_length = 0
    word_count = 0

    for word in words:  # FOR LOOP
        total_length += len(word)
        word_count += 1

    if word_count == 0:
        return 0

    return total_length / word_count


# 4. Count Paragraphs
def count_paragraphs(text):

    if not text:
        return 1

    paragraphs = [p for p in text.split("\n\n") if p.strip()]

    return len(paragraphs)


# 5. Count Sentences
def count_sentences(text):

    if not text:
        return 1

    sentences = re.findall(r'[.!?]', text)

    return len(sentences)


# MENU PROGRAM (WHILE LOOP REQUIRED BY RUBRIC)
while True:

    print("\n----- News Article Text Analysis -----")
    print("1. Count Specific Word")
    print("2. Identify Most Common Word")
    print("3. Calculate Average Word Length")
    print("4. Count Paragraphs")
    print("5. Count Sentences")
    print("6. Exit")

    choice = input("Select an option: ")

    if choice == "1":

        word = input("Enter the word to search: ")

        result = count_specific_word(article, word)

        print("The word", word, "appears", result, "times.")

    elif choice == "2":

        result = identify_most_common_word(article)

        print("Most common word:", result)

    elif choice == "3":

        result = calculate_average_word_length(article)

        print("Average word length:", result)

    elif choice == "4":

        result = count_paragraphs(article)

        print("Number of paragraphs:", result)

    elif choice == "5":

        result = count_sentences(article)

        print("Number of sentences:", result)

    elif choice == "6":

        print("Exiting program.")
        break

    else:

        print("Invalid choice. Please try again.")