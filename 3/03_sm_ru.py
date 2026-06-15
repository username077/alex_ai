# pip install spacy snowballstemmer
# python -m spacy download ru_core_news_sm

import spacy

nlp = spacy.load("ru_core_news_sm")

sentence = "Маленькая зелёная лягушка прыгает через спокойный голубой пруд."
text = nlp(sentence)

dep_names = {
    "advmod": "Наречие",
    "amod": "Прилагательное",
    "aux": "Вспомогательный глагол",
    "case": "Предлог",
    "cc": "Сочинительный союз",
    "compound": "Составной модификатор",
    "conj": "Однородный член",
    "det": "Определитель",
    "dobj": "Прямое дополнение",
    "iobj": "Косвенное дополнение",
    "nsubj": "Подлежащее",
    "obj": "Прямое дополнение",
    "obl": "Обстоятельственное дополнение",
    "pobj": "Объект предлога",
    "prep": "Предложный модификатор",
    "punct": "Знак препинания",
    "ROOT": "Сказуемое",
}

print("-" * 50)
print(f"{'TEXT':30} {'DEP'}")
print("-" * 50)

for token in text:
    readable_dep = dep_names.get(token.dep_, token.dep_)
    print(
        f"{token.text:30} "
        f"{readable_dep}"
    )

print("-" * 50)
# print(spacy.explain("advmod"))