import json


def load_data(file_path):
  """Loads JSON data from a file."""
  with open(file_path, "r", encoding="utf-8") as handle:
    return json.load(handle)


def read_template(file_path):
  """Reads the HTML template file as a string."""
  with open(file_path, "r", encoding="utf-8") as handle:
    return handle.read()


def get_skin_types(animals):
  """Returns a sorted list of unique skin types, labeling missing ones as 'Unknown'."""
  skin_types = set()
  for animal in animals:
    characteristics = animal.get("characteristics", {})
    skin_type = characteristics.get("skin_type")
    skin_types.add(skin_type if skin_type else "Unknown")
  return sorted(skin_types)


def prompt_skin_type(available_types):
  """Displays available skin types and prompts the user until a valid choice is entered."""
  print("Available skin types:")
  for skin_type in available_types:
    print(f"- {skin_type}")

  lookup = {skin_type.lower(): skin_type for skin_type in available_types}

  while True:
    user_choice = input("\nEnter a skin type from the list above: ").strip()
    if user_choice.lower() in lookup:
      return lookup[user_choice.lower()]
    print("Invalid selection. Please enter one of the listed skin types.")


def filter_animals_by_skin_type(animals, selected_skin_type):
  """Filters the list of animals matching the selected skin type."""
  filtered = []
  for animal in animals:
    characteristics = animal.get("characteristics", {})
    skin_type = characteristics.get("skin_type") or "Unknown"
    if skin_type == selected_skin_type:
      filtered.append(animal)
  return filtered


def serialize_animal(animal_obj):
  """Generates a structured HTML card list item for a single animal."""
  name = animal_obj.get("name")
  locations = animal_obj.get("locations", [])
  taxonomy = animal_obj.get("taxonomy", {})
  characteristics = animal_obj.get("characteristics", {})

  fields = [
      ("Scientific Name", taxonomy.get("scientific_name")),
      ("Diet", characteristics.get("diet")),
      ("Location", locations[0] if locations else None),
      ("Type", characteristics.get("type")),
      ("Lifespan", characteristics.get("lifespan")),
      ("Skin Type", characteristics.get("skin_type")),
  ]

  output = '<li class="cards__item">\n'

  if name:
    output += f'  <div class="card__title">{name}</div>\n'

  output += '  <div class="card__text">\n'
  output += '    <ul class="card__details">\n'

  for label, value in fields:
    if value:
      output += (
          f'      <li class="card__detail">'
          f"<strong>{label}:</strong> {value}"
          f"</li>\n"
      )

  output += "    </ul>\n"
  output += "  </div>\n"
  output += "</li>\n"
  return output


def serialize_animals(animals):
  """Generates a formatted HTML string for a list of animals."""
  return "".join(serialize_animal(animal) for animal in animals)


def write_html(file_path, content):
  """Writes the final HTML string to a new file."""
  with open(file_path, "w", encoding="utf-8") as handle:
    handle.write(content)


def main():
  """Main entry point to filter animals by skin type and generate the HTML page."""
  animals_data = load_data("animals_data.json")
  template_content = read_template("animals_template.html")

  available_skin_types = get_skin_types(animals_data)
  selected_skin_type = prompt_skin_type(available_skin_types)
  filtered_animals = filter_animals_by_skin_type(
      animals_data, selected_skin_type
  )

  animals_info = serialize_animals(filtered_animals)
  final_html = template_content.replace(
      "__REPLACE_ANIMALS_INFO__", animals_info
  )

  write_html("animals.html", final_html)
  print(
      f"Successfully generated animals.html with {len(filtered_animals)} "
      f"animal(s) matching '{selected_skin_type}'!"
  )


if __name__ == "__main__":
  main()
