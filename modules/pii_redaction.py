import spacy
import re

nlp = spacy.load("en_core_web_sm")

def redact_pii(text):
    doc = nlp(text)
    redacted_text = text

    for ent in doc.ents:
        if ent.label_ in ["PERSON", "GPE", "ORG"]:
            redacted_text = redacted_text.replace(ent.text, "[REDACTED]")

    redacted_text = re.sub(r'\b\d{10}\b', '[REDACTED_PHONE]', redacted_text)
    redacted_text = re.sub(r'\S+@\S+', '[REDACTED_EMAIL]', redacted_text)

    return redacted_text