from zad_4_04_ebook import Ebook


def main():
    book = Ebook('The Hobbit', 'J. R. R. Tolkien', 310)
    book.open()
    book.show_status()
    for i in range(4):
        book.next_page()
    book.previous_page()
    book.show_status()
    book.close()
    book.next_page()
    book.previous_page()


if __name__ == '__main__':
    main()
