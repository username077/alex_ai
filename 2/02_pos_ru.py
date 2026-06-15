# pip install spacy snowballstemmer
# python -m spacy download ru_core_news_sm

import spacy

nlp = spacy.load("ru_core_news_sm")

sentence = "Маленькая зелёная лягушка прыгает через спокойный голубой пруд."
text = nlp(sentence)

pos_ru = {
    "ADJ": "Прилагательное",
    "ADP": "Предлог",
    "ADV": "Наречие",
    "AUX": "Вспомогательный глагол",
    "CCONJ": "Сочинительный союз",
    "DET": "Определитель",
    "INTJ": "Междометие",
    "NOUN": "Существительное",
    "NUM": "Числительное",
    "PART": "Частица",
    "PRON": "Местоимение",
    "PROPN": "Имя собственное",
    "PUNCT": "Знак препинания",
    "SCONJ": "Подчинительный союз",
    "SYM": "Символ",
    "VERB": "Глагол",
    "X": "Другое",
}
print("-" * 50)
print(f"{'TEXT':30} {'POS'}")
print("-" * 50)

for token in text:
    readable_pos = pos_ru.get(token.pos_, token.pos_)
    print(f"{token.text:30} {readable_pos}")
print("-" * 50)