import random

TRANSITIONS = {
"<START>": {"Сегодня": 0.5, "Вчера": 0.5},

"Сегодня": {"я": 0.7, "мы": 0.3},
"Вчера": {"я": 0.6, "мы": 0.4},

"я": {"смотрел": 0.5, "готовил": 0.5},
"мы": {"смотрели": 0.6, "готовили": 0.4},

"смотрел": {"фильм": 0.8, "сериал": 0.2},
"смотрели": {"фильм": 0.7, "сериал": 0.3},

"готовил": {"ужин": 0.9, "суп": 0.1},
"готовили": {"ужин": 0.85, "суп": 0.15},

"фильм": {"вечером.": 1.0},
"сериал": {"дома.": 1.0},

"ужин": {"дома.": 1.0},
"суп": {"вечером.": 1.0},

"вечером.": {"<END>": 1.0},
"дома.": {"<END>": 1.0}
}

def weighted_choice(options):
    words = list(options.keys())
    weights = list(options.values())
    if not options:
        raise ValueError("State has no outgoing transitions")
    return random.choices(words, weights=weights, k=1)[0]

def generate_sentence(transitions):
    current = "<START>"
    result = []

    while current != "<END>":
        if current not in transitions:
            raise KeyError(f"No transitions found for state: {current}")
        next_word = weighted_choice(transitions[current])
        if next_word != "<END>":
            result.append(next_word)
        current = next_word
    return " ".join(result)

for i in range(5):
    print(generate_sentence(TRANSITIONS))


    #Вчера мы смотрели сериал дома.
#Вчера мы смотрели фильм вечером.
#Вчера я смотрел фильм вечером.
#Вчера мы готовили ужин дома.