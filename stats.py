
def get_book_text(path_to_file):

    with open(path_to_file) as f:
        # do something with f (the file) here

        # f is a file object
        file_contents = f.read()

    return file_contents

def get_word_count(book_text):
    words = book_text.split()
    rtn = len(words)
    return rtn

def get_character_count(book_text):

    rtn = {}

    book_text = book_text.lower()
    book_words = book_text.split()

    for word in book_words:
        for c in word:
            if c in rtn:
                rtn[c] += 1
            else:
                rtn[c] = 1
        
    return rtn

def sort_on(items):
    return items["num"]

def sorted_characters(character_counts):
    rtn = []

    print(character_counts)

    for character, cnt in character_counts.items():
        rtn.append({"char":character, "num": cnt})

    rtn.sort(reverse=True, key=sort_on)

    for item in rtn:
        print(item["char"] + ": " + str(item["num"]))