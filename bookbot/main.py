import sys
from stats import get_book_word_count, report_book_stats, chars_dict_to_sorted_lists

def main():
    # check commandline args
    args = sys.argv
    if len(args) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = args[1]

    # book_path = "books/frankenstein.txt"
    book_text = get_book_text(book_path)
    num_words = get_book_word_count(book_text)
    # get stats per character
    book_char_stats = report_book_stats(book_text)
    # get the sorted stats
    sorted_char_stats = chars_dict_to_sorted_lists(book_char_stats)
    print_report(book_path=book_path, word_count=num_words, sorted_chars=sorted_char_stats)

def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        file_contents = f.read()

    return file_contents

def print_report(book_path: str, word_count:int, sorted_chars: list[tuple[str, int]]):
    # print the header section
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")

    for sorted_char in sorted_chars:
        char = sorted_char[0]
        count = sorted_char[1]
        if not char.isalpha():
            continue
        print(f"{char}: {count}")
    
    print("============= END ===============")

main()
