# Novel Recommendation Chatbot
book_db = {
    "J.K. Rowling": {
        "Fantasy Magical": ["Harry Potter and the Sorcerer's Stone", "Harry Potter and the Chamber of Secrets"]
    },
    "JKS Manga": {
        "Fantasy fiction": ["My Vampire System", "My Dragon System"]
    },
    "Eiichiro Oda": {
        "Manga": ["One Piece", "One Piece: Volume 1"]
    },
    "Agatha Christie": {
        "Mystery": ["Murder on the Orient Express", "And Then There Were None"]
    },
    "George Orwell": {
        "Dystopian": ["1984", "Animal Farm"]
    },
    "Jonathan Swift": {
        "Adventure": ["Gulliver's Travels", "1726"]
    },
    "Stephenie Meyer": {
        "Romance": ["Twilight Book 1", "Twilight Book 2"]
    }
}

def recommend_by_author(author):
    if author in book_db:
        print(f"\nBooks by {author}:")
        for genre, books in book_db[author].items():
            print(f"Genre: {genre}")
            for book in books:
                print(f"- {book}")
    else:
        print(f"\nSorry, no books found for author '{author}'.")

def recommend_by_genre(genre):
    found = False
    print(f"\nBooks in genre '{genre}':")
    for author, genres in book_db.items():
        for g, books in genres.items():
            if genre.lower() in g.lower():
                found = True
                print(f"Author: {author}")
                for book in books:
                    print(f"- {book}")
    if not found:
        print(f"Sorry, no books found in genre '{genre}'.")

# Chat loop
print("@@@ Welcome to the Book Recommendation Chatbot!")
while True:
    user_input = input("\nEnter a genre or author name (or type 'exit' to quit): ")
    if user_input.lower() == 'exit':
        print("Goodbye! Happy reading!")
        break
    if user_input in book_db:
        recommend_by_author(user_input)
    else:
        recommend_by_genre(user_input)

