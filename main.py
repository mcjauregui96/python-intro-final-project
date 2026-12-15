import requests 
import matplotlib.pyplot as plt
import datetime
API_URL = "https://pokeapi.co/api/v2/pokemon/{name}"  # one Pokémon at a time


def fetch_data():
    name = input("Enter a Pokémon name: ").strip().lower()
    """Fetch data from the API. Returns a list of JSON objects."""
    try:
        response = requests.get(API_URL.format(name=name), timeout=10)
        response.raise_for_status()
        return [response.json()]
    except requests.exceptions.RequestException as e:
        print(f"Could not fetch {name}: {e}")
        return []
    
    
    
def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    records = []

    for item in data:
        try:
            stats = {stat["stat"]["name"]: stat["base_stat"] for stat in item["stats"]}
            records.append({
                "name": item["name"],
                "types": [type["type"]["name"] for type in item["types"]],
                "abilities": [ability["ability"]["name"] for ability in item["abilities"]],
                "hp": stats.get("hp", 0),
                "attack": stats.get("attack", 0),
                "defense": stats.get("defense", 0),
                "special-attack": stats.get("special-attack", 0),
                "special-defense": stats.get("special-defense", 0),
                "speed": stats.get("speed", 0),
            })
        except (KeyError, TypeError):
            # skip any malformed record rather than crashing
            continue
    return records


def display_results(results):
    """Print results to the terminal in a readable format."""
    if not results:
        print("No results to display.")
        return
    stats = ["hp", "attack", "defense", "special-attack", "special-defense", "speed"]
    for p in results:
        total = sum(p[k] for k in stats)
        print(f"\n=== {p['name'].capitalize()} ===")
        print(f"Type(s):   {', '.join(p['types'])}")
        print(f"Abilities: {', '.join(p['abilities'])}")
        print("-" * 34)
        print(f"HP:             {p['hp']:>4}")
        print(f"Attack:         {p['attack']:>4}")
        print(f"Defense:        {p['defense']:>4}")
        print(f"Sp. Attack:     {p['special-attack']:>4}")
        print(f"Sp. Defense:    {p['special-defense']:>4}") 
        print(f"Speed:          {p['speed']:>4}")
        print(f"{'Total':<15} {total:>4}")

def poke_chart(results):
    # Pokemon data visualization
    labels = ["hp", "attack", "defense", "special-attack", "special-defense", "speed"]
    values = [results[0][k] for k in  labels]
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    plt.bar(labels, values)
    plt.xlabel("Stat Categories")
    plt.ylabel("Base-Stat Value")
    plt.title(f'Pokémon Stats: {results[0]["name"].capitalize()}')
    plt.tight_layout()
    plt.savefig(f"{results[0]['name']}_{timestamp}.png")
    plt.show()
    print(f"Chart saved as {results[0]['name']}_{timestamp}.png")

def main():
    data = fetch_data()
    if not data:
        return
    records = process_data(data)
    display_results(records)
    poke_chart(records)

if __name__ == "__main__":
    main()
