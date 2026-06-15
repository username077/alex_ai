# pip install spacy snowballstemmer
# python -m spacy download ru_core_news_sm

import spacy
import snowballstemmer

nlp = spacy.load("ru_core_news_sm")

sentence = " Старая машина внезапно перестала работать."

text = nlp(sentence)
print("-" * 50)
print(f"{'WORDFORM':16} {'LEMMA':16} {'STEM'}")
print("-" * 50)
for token in text:
    print(
        f"{token.text:16} "
        f"{token.lemma_:16} "
        f"{snowballstemmer.stemmer('russian').stemWord(token.text)}"
    )
print("-" * 50)