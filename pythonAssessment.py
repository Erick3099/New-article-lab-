import os

def count_specific_word(text, search_word):
    if text.strip() == "" or search_word.strip() == "":
        return 0

    words = text.lower().split()
    count = 0

    for word in words:
        word = word.strip(".,!?\"'()")
        if word == search_word.lower():
            count += 1

    return count


def identify_most_common_word(text):
    if text.strip() == "":
        return None

    words = text.lower().split()
    counts = {}

    for word in words:
        word = word.strip(".,!?\"'()")

        if word:
            if word in counts:
                counts[word] += 1
            else:
                counts[word] = 1

    most_common = None
    highest = 0

    for word in counts:
        if counts[word] > highest:
            highest = counts[word]
            most_common = word

    return most_common


def calculate_average_word_length(text):
    if text.strip() == "":
        return 0

    words = text.split()
    total = 0
    count = 0

    for word in words:
        clean_word = word.strip(".,!?;:\"'()[]{}")

        if clean_word != "":
            total += len(clean_word)
            count += 1

    if count == 0:
        return 0
    else:
        return total / count


def count_paragraphs(text):
    if text.strip() == "":
        return 1

    paragraphs = [p for p in text.split("\n\n") if p.strip() != ""]
    return len(paragraphs)


def count_sentences(text):
    if text.strip() == "":
        return 1

    count = 0

    for char in text:
        if char in ".!?":
            count += 1

    return count


def load_article():
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "news_article.txt")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("Error: news_article.txt not found in the same folder.")
        return None


def main():
    article_text = load_article()

    if article_text is None:
        return

    while True:
        print("<< News Article Text Analysis results >>")
        print("1. Count specific word")
        print("2. Identify most common word")
        print("3. Calculate average word length")
        print("4. Count paragraphs")
        print("5. Count sentences")
        print("6. Exit")

        choice = input("Select an option between (1-6): ")

        if choice == "1":
            search_word = input("Enter the word to search for: ")
            result = count_specific_word(article_text, search_word)
            print(f"The word '{search_word}' appears {result} times.")

        elif choice == "2":
            result = identify_most_common_word(article_text)
            print(f"The most common word is: {result}")

        elif choice == "3":
            result = calculate_average_word_length(article_text)
            print(f"The average word length is: {result:.2f}")

        elif choice == "4":
            result = count_paragraphs(article_text)
            print(f"Number of paragraphs: {result}")

        elif choice == "5":
            result = count_sentences(article_text)
            print(f"Number of sentences: {result}")

        elif choice == "6":
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a number between 1 & 6.")


if __name__ == "__main__":
    main()