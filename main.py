import sys
from stats import count_words, count_chars, sort_dict


def get_book_text(filepath):
    file_contents = ""
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    chars = sort_dict(count_chars(book_text))
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words(book_text)} total words")
    print("------- Character Count -------")
    for char in chars:
        print(str(char["name"]) + ": " + str(char["num"]))
    print("============= END ===============")


# Entry point
main()
    