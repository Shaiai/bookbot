def get_num_words(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        words = file.read()
        number_of_words = len(words.split())
        return f"Found {number_of_words} total words"

def get_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()


def get_char_count(text):
    char_counter = {}
    for char in text:
        char = char.lower()
        if char in char_counter:
            char_counter[char] += 1
        else:
            char_counter[char] = 1
    return char_counter

def sort_on(items):
    return items["num"]

def sorted_dictionary(char_dict):
    return sorted(char_dict.items(), key=lambda item: item[1], reverse=True)
