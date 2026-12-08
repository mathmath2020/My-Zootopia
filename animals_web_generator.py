import json


def load_data(file_path):
  """Loads JSON data from a file."""
  with open(file_path, "r", encoding="utf-8") as handle:
    return json.load(handle)


def read_template(file_path):
  """Reads the HTML template file as a string."""
  with open(file_path, "r", encoding="utf-8") as handle:
    return handle.read()


def serialize_animals(animals):
  """Generates a formatted string with all animals' details."""
  output = ""
  for animal in animals:
    name = animal.get("name")
    locations = animal.get("locations", [])
    characteristics = animal.get("characteristics", {})
    diet = characteristics.get("diet")
    animal_type = characteristics.get("type")
    output += '<li class="cards__item">'

    if name:
      output += f"Name: {name}<br/>\n"
    if diet:
      output += f"Diet: {diet}<br/>\n"
    if locations:
      output += f"Location: {locations[0]}<br/>\n"
    if animal_type:
      output += f"Type: {animal_type}<br/>\n"

    # Add a blank line between animals
    output += "\n"
    output += '</li>'
  return output


def write_html(file_path, content):
  """Writes the final HTML string to a new file."""
  with open(file_path, "w", encoding="utf-8") as handle:
    handle.write(content)


def main():
  # 1. Load data and read template
  animals_data = load_data("animals_data.json")
  template_content = read_template("animals_template.html")

  # 2. Generate the animals string
  animals_info = serialize_animals(animals_data)

  # 3. Replace the placeholder with the generated string
  final_html = template_content.replace(
      "__REPLACE_ANIMALS_INFO__", animals_info
  )

  # 4. Write the new HTML content to animals.html
  write_html("animals.html", final_html)
  print("Successfully generated animals.html!")


if __name__ == "__main__":
  main()