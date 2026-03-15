# Oppgave: Bibliotek med filinnlesing og exceptions

class LibraryError(Exception):
    """Ett felles unntak for alle feil i biblioteket."""
    pass


class Book:
    def __init__(self, title, author, year):
        self._title = title
        self._author = author
        self._year = year

    def __str__(self):
        return f"{self._title} ({self._year})"


class Novel(Book):
    pass


class Textbook(Book):
    pass


class Library:
    def __init__(self):
        self._books = []
        self._borrowed = []

    def load_from_file(self, filename): 
        """Leser bøker fra fil og legger dem i self.books."""
        try:
            with open(filename, "r", encoding="utf-8") as f: #hele denne blokken var todo
                content = f.readlines()
                success = 0
                for i, line in enumerate(content):
                    try: #Jeg har valgt å implementere en løsning som håndterer dårlige linjer i filen uten å avslutte hele lesingen
                        split_line = line.rstrip().split(";")
                        if len(split_line) != 4:
                            raise LibraryError(f"Feil antall eller ingen felt")
                        title = split_line[0]
                        if title == "": #validering for tittel
                            raise LibraryError(f"Tom tittel")
                        author = split_line[1] #antar at en tom forfatterfelt er lov, ellers kan det implementeres samme sjekk som over
                        try: #Validering for årstall
                            year = int(split_line[2])
                        except ValueError:
                            raise LibraryError(f"Feil i årstall")
                        genre = split_line[3]
                        if genre == 'Novel': #Validering for type; siden vi har bare 2 kjente typer her bruker jeg en if-elif-else; det er ikke en bra løsning hvis man vil ha mer fleksibilitet.
                            self._books.append(Novel(title, author, year))
                            success += 1
                        elif genre == 'Textbook':
                            self._books.append(Textbook(title, author, year))
                            success += 1
                        else:
                            raise LibraryError(f"Ukjent genre")
                    except LibraryError as e:
                        print(f"Linje {i+1} i {filename}: {e}")
                if success == 0:
                    raise LibraryError(f"Ingenting i filens innhold oppfyller programmets krav")
                print(f"{success} bøker importert fra {filename}")
        except OSError:
            raise LibraryError(f"Kunne ikke åpne filen: {filename}")


    #TODO: Titlene er per nå case sensitive. Det kan lett implementeres med .lower(); per nå er det ikke behov for det.

    def borrow(self, title): #denne var pass
        """Lån en bok hvis mulig."""
        #siden vi ikke har implementert brukere her, sjekker jeg bare mot borrowed.
        if len(self._borrowed) >= 3:
            raise LibraryError("Du har allerede lånt 3 bøker, du må returnere noe før du kan låne igjen!")
        found_book = None
        for book in self._books:
            if book._title == str(title):
                found_book = book
        if found_book:
            self._borrowed.append(found_book)
            self._books.remove(found_book)
            print(f"Bok '{title}' lånt! Antall lånte bøker: {len(self._borrowed)}")
        else:
            raise LibraryError(f"Fant ingen bok med tittel {title} tilgjengelig i biblioteket")


    def return_book(self, title): #denne var pass
        """Lever tilbake en bok."""
        found_book = None
        for book in self._borrowed:
            if book._title == str(title):
                found_book = book
        if found_book:
            self._books.append(found_book)
            self._borrowed.remove(found_book)
            print(f"Bok '{title}' returnert!")
        else:
            raise LibraryError(f"Fant ingen bok med tittel {title} blant lånte bøker!")



def main():
    lib = Library()

    try: #Med måten jeg har implementert innlasting på blir denne try-blokken kun brukt hvis filen er borte eller helt ubrukelig.
        lib.load_from_file("book.txt") 
    except LibraryError as e: 
        print("Feil ved innlasting:", e) 
    # Eksempel på testing:
    try:
        lib.borrow("Dune")
        lib.borrow("The Hobbit")
        lib.borrow("Python 101")
        lib.borrow("En bok for mye")  # skal gi feil
    except LibraryError as e:
        print("Feil:", e)

    try:
        lib.return_book("Dune")
    except LibraryError as e:
        print("Feil:", e)


if __name__ == "__main__":
    main()
