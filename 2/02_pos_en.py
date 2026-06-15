# pip install spacy snowballstemmer
# python -m spacy download en_core_web_sm

import spacy

nlp = spacy.load("en_core_web_sm")

sentence = "The small green frog hops across the calm blue pond."
text = nlp(sentence)

pos_names = {
    "ADJ": "Adjective",
    "ADP": "Preposition",
    "ADV": "Adverb",
    "AUX": "Auxiliary verb",
    "CCONJ": "Coordinating conjunction",
    "DET": "Determiner",
    "INTJ": "Interjection",
    "NOUN": "Noun",
    "NUM": "Numeral",
    "PART": "Particle",
    "PRON": "Pronoun",
    "PROPN": "Proper noun",
    "PUNCT": "Punctuation",
    "SCONJ": "Subordinating conjunction",
    "SYM": "Symbol",
    "VERB": "Verb",
    "X": "Other",
}
print("-" * 50)
print(f"{'TEXT':30} {'POS'}")
print("-" * 50)

for token in text:
    readable_pos = pos_names.get(token.pos_, token.pos_)
    print(f"{token.text:30} {readable_pos}")
print("-" * 50)