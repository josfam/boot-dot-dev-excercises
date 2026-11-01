def get_book_word_count(book_text: str) -> int:
    word_count = len(book_text.split())
    return word_count

def report_book_stats(book_text: str) -> dict[str, int]:
    book_stats:dict = {}

    for char in book_text:
        lower_char = char.lower()
        if lower_char not in book_stats:
            book_stats[lower_char] = 1
        else:
            book_stats[lower_char] += 1

    return book_stats

def sort_on(char_count_pair: tuple[str, int]) -> int:
    return char_count_pair[1]

def chars_dict_to_sorted_lists(chars_dict: dict[str, int]) -> list[tuple[str, int]]:
    char_counts: list[tuple[str, int]] = []

    for char in chars_dict:
        count = chars_dict[char]
        char_counts.append((char, count))

    sorted_char_counts = sorted(char_counts, reverse=True, key=sort_on)

    return sorted_char_counts
