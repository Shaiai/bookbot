from stats import get_num_words, get_char_count, get_text, sorted_dictionary
import sys



def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
     
    file_text = get_text(sys.argv[1])

    print(f"============ BOOKBOT ============")

    print("Analyzing book found at books/frankenstein.txt...")

    print("----------- Word Count ----------")

    print(get_num_words(sys.argv[1]))

    print("--------- Character Count -------")

    char_dict = get_char_count(file_text)
    sorted_char_dicts = sorted_dictionary(char_dict)
    for char, count in sorted_char_dicts:
        if char.isalpha():
            print(f"{char}: {count}")

main()