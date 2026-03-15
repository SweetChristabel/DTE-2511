import pickle
from pathlib import Path

# with_name gir samme katalog som denne fila (__file__), bare med nytt navn
VEHICLE_FILE = Path(__file__).with_name("vehicles.dat")


class Vehicle:
	"""Holder opplysninger om ett kjøretøy."""

	def __init__(self, regnr, merke, modell, modellaar, kilometerstand, pris):
		self._regnr = regnr
		self._merke = merke
		self._modell = modell
		self._modellaar = modellaar
		self._kilometerstand = kilometerstand
		self._pris = pris

	def __str__(self):
		return (
			f"{self._regnr}: {self._merke} {self._modell} "
			f"({self._modellaar}), {self._kilometerstand} km, NOK {self._pris}"
		)


def load_vehicles():
    """Hent lagret dictionary fra fil hvis den finnes."""
    if not VEHICLE_FILE.exists():
        return {}

    try:
        with VEHICLE_FILE.open("rb") as fh:
            data = pickle.load(fh)
            return data if isinstance(data, dict) else {}
    except Exception:
        print("Advarsel: Kunne ikke laste tidligere data, starter tomt.")
        return {}


def save_vehicles(vehicles):
    with VEHICLE_FILE.open("wb") as fh:
        pickle.dump(vehicles, fh)


def list_vehicles(vehicles):
    if vehicles:
        for vehicle in vehicles.values():
            print(vehicle)

    else:
        print("Ingen kjøretoy funnet")


def find_vehicle(vehicles):
    regnr = input("Sok regnr: ").strip().upper()
    vehicle = vehicles.get(regnr)
    if vehicle:
        print(vehicle)
    else:
        print("Fant ingen med det regnr.")


def add_vehicle(vehicles):
    regnr = input("Skriv inn registreringsnummer: ").strip()
    merke = input("Merke: ").strip()
    modell = input("Modell: ").strip()
    try:
        modellaar = int(input("Årstall: ").strip())
        kilometerstand = int(input("Kilometerstand: ").strip())
        pris = int(input("Pris: ").strip())
    except ValueError:
        print("Ugyldig verdi - sjekk at du har bare skrevet inn tall. Kjøretøy ikke lagret.")
    else:
        vehicles[regnr] = Vehicle(regnr, merke, modell, modellaar, kilometerstand, pris)


def delete_vehicle(vehicles):
    regnr = input("Skriv inn registreringsnummer på kjøretøyet du ønsker å slette: ").strip()
    if regnr in vehicles:
        removed = vehicles.pop(regnr)
        print(f"Slettet {removed} fra systemet")

    else:
        print(f"Fant ingen kjøretøy med registreringsnummeret {regnr}")


def show_menu():
    print(
        "\n" "1) List alle\n"
        "2) Legg til\n"
        "3) Sok\n"
        "4) Slett\n"
        "5) Lagre\n"
        "6) Quit"
    )


def main():
    vehicles = load_vehicles()

    while True:
        show_menu()
        try:
            choice = int(input("Velg 1-6: ").strip())
            if choice <1 or choice >6:
                raise ValueError
        except ValueError:
            print("Ugyldig valg, skriv et tall 1-6.")
            continue

        if choice == 1:
            list_vehicles(vehicles)
        elif choice == 2:
            add_vehicle(vehicles)
        elif choice == 3:
            find_vehicle(vehicles)
        elif choice == 4:
            delete_vehicle(vehicles)
        elif choice == 5:
            save_vehicles(vehicles)
            print("Lagret til fil.")
        elif choice == 6:
            save_vehicles(vehicles)
            print("Data lagret. Avslutter.")
            break
        else:
            print("Velg et tall mellom 1 og 6.")

        input("\nTrykk Enter for aa fortsette...")


if __name__ == "__main__":
    main()