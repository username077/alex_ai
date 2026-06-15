# pip install spacy
# python -m spacy download en_core_web_sm

import spacy

nlp = spacy.load("en_core_web_sm")

sentence = "The small green frog hops across the calm blue pond."
text = nlp(sentence)

dep_names = {
    "advmod": "Adverbial modifier",
    "amod": "Adjectival modifier",
    "aux": "Auxiliary",
    "case": "Case marker",
    "cc": "Coordinating conjunction",
    "compound": "Compound modifier",
    "conj": "Conjunct",
    "det": "Determiner",
    "dobj": "Direct object",
    "iobj": "Indirect object",
    "nsubj": "Nominal subject",
    "obj": "Object",
    "obl": "Oblique nominal",
    "pobj": "Object of preposition",
    "prep": "Prepositional modifier",
    "punct": "Punctuation",
    "ROOT": "Predicate",
}

print("-" * 50)
print(f"{'TEXT':30} {'DEP'}")
print("-" * 50)

for token in text:
    readable_dep = dep_names.get(token.dep_, token.dep_)
    print(f"{token.text:30} {readable_dep}")

print("-" * 50)