import spacy

# Load model
nlp = spacy.load("en_core_web_sm")

# Sample text
text = """
Elon Musk is the CEO of Tesla.
He visited India and attended a conference in New Delhi.
"""

# Process text
doc = nlp(text)

print("Named Entities:")
print("-" * 30)

for ent in doc.ents:
    print(ent.text, "-", ent.label_)