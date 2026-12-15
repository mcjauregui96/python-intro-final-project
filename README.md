# [Pokemon-finder]

This program will find your favorite pokemon stats.

## API

This project uses the [PokeApi](https://pokeapi.co/api/v2/pokemon/{name}) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/mcjauregui96/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

The program will ask the user to enter the name of the pokemon and it will list its stats and other characteristics.
Ex: 
Enter a Pokémon name: bulbasaur

=== Bulbasaur ===
Type(s):   grass, poison
Abilities: overgrow, chlorophyll
----------------------------------
HP:               45
Attack:           49
Defense:          49
Sp. Attack:       65
Sp. Defense:      65
Speed:            45
Total            318

## CLI Interactions


- **Look up by name** — enter a name to see details for one specific record

## Option A - Data Visualization

The program creates a graph containing the stats of the pokemon you are searching for. The image will be save with the pokemon's name as a PNG file. After the image is created, you must close the window to exit the program.

## Pokemon data visualization code:
    labels = ["hp", "attack", "defense", "special-attack", "special-defense", "speed"]
    values = [results[0]["hp"], results[0]["attack"], results[0]["defense"], results[0]["special-attack"], results[0]["special-defense"], results[0]["speed"]]
    
    plt.bar(labels, values)
    plt.xlabel("Stats")
    plt.ylabel("Count")
    plt.title(f'Pokémon Stats: {results[0]["name"].capitalize()}')
    plt.tight_layout()
    plt.savefig(f"{results[0]['name']}.png")
    plt.show()