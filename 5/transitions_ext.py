import json

with open("transitions.json", "r", encoding="utf-8-sig") as f:
    TRANSITIONS = json.load(f)

def highest_choice(options):
    if not options:
        raise ValueError("State has no outgoing transitions")
    return max(options, key=options.get)

def generate_sentence(transitions):
    current = "<START>"
    result = []

    while current != "<END>":
        if current not in transitions:
            raise KeyError(f"No transitions found for state: {current}")
        next_word = highest_choice(transitions[current])

        if next_word != "<END>":
            result.append(next_word)
        current = next_word
    return " ".join(result)

print(generate_sentence(TRANSITIONS))

#Сегодня я смотрел фильм вечером.