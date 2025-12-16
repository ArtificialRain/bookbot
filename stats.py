def count_words(text):
    word_list = text.split()
    return len(word_list)


def count_chars(text):
    char_dict = {}
    for char in text:
        lchar = char.lower()
        if lchar in char_dict:
            char_dict[lchar] += 1
        else:
            char_dict[lchar] = 1
    return char_dict


def sort_on(items):
    return items["num"]


def sort_dict(unsorted_dict):
    sorted_list = []
    for key in unsorted_dict:
        if key.isalpha():
            sorted_list.append({"name": key, "num": unsorted_dict[key]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list
    