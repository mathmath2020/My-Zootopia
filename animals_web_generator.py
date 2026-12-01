import json


def load_data(file_path):
  """ Loads a JSON file """
  with open(file_path, "r", encoding="utf-8") as handle:
    return json.load(handle)


def print_animal_details(animals_data):
  """Safely extracts and prints animal information."""
  for animal in animals_data:
    # Safely get top-level keys
    name = animal.get("name")
    locations = animal.get("locations", [])

    # Safely get nested 'characteristics' dictionary
    characteristics = animal.get("characteristics", {})
    diet = characteristics.get("diet")
    animal_type = characteristics.get("type")

    # Print values only if they exist
    if name:
      print(f"Name: {name}")
    if diet:
      print(f"Diet: {diet}")
    if locations:
      print(f"Location: {locations[0]}")
    if animal_type:
      print(f"Type: {animal_type}")
    print()


def main():
  animals_data = load_data("animals_data.json")
  print_animal_details(animals_data)


if __name__ == "__main__":
  main()