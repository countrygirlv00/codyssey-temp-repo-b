import sys

from word_count import count_words


def main(path):
    with open(path, encoding="utf-8") as f:
        for word, n in count_words(f.read()).most_common(10):
            print(word, n)


if __name__ == "__main__":
    main(sys.argv[1])
