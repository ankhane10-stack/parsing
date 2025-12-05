import spacy
nlp = spacy.load("en_core_web_sm")
doc = nlp("This is a sample sentence.")
for token in doc:
    print(token.text, token.lemma_, token.pos_, token.is_stop)
    