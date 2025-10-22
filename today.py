import sys
import string

# "{place} - word "{word}" {count} times"

def words_from_file(file_name):
    with open(file_name) as file:
        text = file.read()

    raw_words = text.split()

    words = []

    for word in raw_words:
        words.append(word.strip(string.punctuation).lower())

    return words


def count_words(words):
    word_freq = {}

    for word in words:
        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1
    
    return word_freq

def main(file_name, top_n):
    word_freq = count_words(words_from_file(file_name))
    
    sorted_freq = sorted(word_freq.items(), key=lambda word_count: word_count[1], reverse=True)

    for i in range(top_n):
        print(sorted_freq[i])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python {0} <file_name> <top_n>".format(sys.argv[0]))
    else:
        file_name = sys.argv[1]
        try:
            top_n = int(sys.argv[2])
            if top_n > 0:
                main(file_name, top_n)
            else:
                print("Error: top_n must be positive.")
        except ValueError:
            print("Error: top_n must be an integer")
