import requests

API_URL = "https://pokeapi.co/api/v2/pokemon/{name}"  # one Pokémon at a time


POKEMON_NAMES = ["bulbasaur", "charmander", "squirtle", "pikachu", "eevee"]

def fetch_data():
    records = []
    for name in POKEMON_NAMES:
        try:
            url = f"https://pokeapi.co/api/v2/pokemon/{name}"
            response = requests.get(url)
            response.raise_for_status()
            records.append(response.json())
        except requests.exceptions.RequestException as e:
            print(f"Could not fetch {name}: {e}")
    return records
    

def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""




def display_results(results):
    """Print results to the terminal in a readable format."""
    

    
    
def main():
    data = fetch_data()
    print(data)


if __name__ == "__main__":
    main()
