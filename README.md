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


## CLI Interactions


- **Look up by name** — enter a name to see details for one specific record.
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

## Option A - Data Visualization

poke_chart() creates a bar chart containing the stats of the pokemon you are searching for. The image will be save with the pokemon's name and timestamp as a PNG file. After the image is created, you must close the window to exit the program.

## Pokemon data visualization code:
   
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
