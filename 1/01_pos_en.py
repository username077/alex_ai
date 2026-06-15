# pip install spacy snowballstemmer
# python -m spacy download en_core_web_sm

import spacy
import snowballstemmer

nlp = spacy.load("en_core_web_sm")

sentence = "SThe old machine stopped working suddenly."

text = nlp(sentence)
print("-" * 50)
print(f"{'WORDFORM':16} {'LEMMA':16} {'STEM'}")
print("-" * 50)
for token in text:
    print(
        f"{token.text:16} "
        f"{token.lemma_:16} "
        f"{snowballstemmer.stemmer('english').stemWord(token.text)}"
    )
print("-" * 50)