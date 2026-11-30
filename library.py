def find_books(library):
    bookmarks = []

    for title in library:
        if title[0] == title[-1]:
            bookmarks.append(title)


        print("matched words", bookmarks)
        print("count", len(bookmarks))

find_books(["def", "fgh", "dfd", "1881"])

