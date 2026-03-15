from pathlib import Path

def compare_files(file1, file2):
    try:
        with open(file1, "r", encoding="utf-8") as f1, open(file2, "r", encoding="utf-8") as f2:
            text1 = f1.read()
            text2 = f2.read()
    except FileNotFoundError as e:
        print(f"\n✗ Feil: Fant ikke filen '{e.filename}'")
        return
    except OSError as e:
        print(f"\n✗ Feil ved lesing av fil: {e}")
        return

    unique_words1 = set(text1.split())
    unique_words2 = set(text2.split())



    union = unique_words1 | unique_words2
    count = len(union)
    intersection = unique_words1 & unique_words2

    difference1 = unique_words1 - unique_words2
    difference2 = unique_words2 - unique_words1

    symm_difference = unique_words1 ^ unique_words2

    print(f"--- Filene inneholder {count} unike ord ---")
    print(f"--- Alle unike ord i begge filer ---\n {union}")
    print(f"--- Ord som finnes i begge filer ---\n {intersection}")
    print(f"--- Ord funnet i {file1.name} men ikke i {file2.name} ---\n{difference1}")
    print(f"--- Ord funnet i {file2.name} men ikke i {file1.name} ---\n{difference2}")
    print(f"--- Ord funnet i enten {file1.name} eller {file2.name} men ikke begge---\n{symm_difference}")


def list_text_files(directory):
    """Viser alle .txt filer i angitt katalog."""
    txt_files = sorted(directory.glob("*.txt"))
    if txt_files:
        print("\nTilgjengelige .txt filer i katalogen:")
        for file in txt_files:
            print(f"  - {file.name}")
    else:
        print("\nIngen .txt filer funnet i katalogen.")


if __name__ == "__main__":
    # Finn katalogen der dette scriptet ligger
    script_dir = Path(__file__).parent

    print("Filene skal ligge i samme katalog som dette scriptet.")
    print(f"Katalog: {script_dir}")

    # Vis tilgjengelige .txt filer
    list_text_files(script_dir)

    print()
    file1 = input("Filnavn for første fil: ").strip()
    file2 = input("Filnavn for andre fil: ").strip()

    compare_files(script_dir / file1, script_dir / file2)
