
import sys
from stats import get_word_count, get_book_text, get_character_count, sorted_characters

def check_input():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    

def main():

    check_input()

    book_path = sys.argv[1]

    book_text = get_book_text(book_path)
    word_count = get_word_count(book_text)
    print(f"Found {word_count} total words")
    character_counts = get_character_count(book_text)
    sorted_characters(character_counts)
    
main()
