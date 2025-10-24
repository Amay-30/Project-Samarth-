import spacy

class NLPEngine:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")

    def parse_question(self, question):
        doc = self.nlp(question)
        entities = {
            "states": [],
            "districts": [],
            "crops": [],
            "years": [],
            "metrics": []
        }

        # Extract entities
        for ent in doc.ents:
            if ent.label_ == "GPE" and ent.text in ["Maharashtra", "Karnataka", "Punjab", "Uttar Pradesh", "Bihar", "Tamil Nadu", "Gujarat", "Madhya Pradesh", "Odisha", "Kerala", "Himachal Pradesh", "Andhra Pradesh", "Rajasthan"]:
                entities["states"].append(ent.text)
            elif ent.text.isdigit() and len(ent.text) == 4:  # Simple check for years
                entities["years"].append(ent.text)

        # Extract crops and metrics using keyword matching
        crop_keywords = ["wheat", "rice", "maize", "sugarcane", "cotton", "pulses", "sorghum", "groundnut", "coconut", "tea", "coffee", "spices", "apple"]
        metric_keywords = ["production", "rainfall", "yield", "trend", "impact", "pattern"]

        for token in doc:
            if token.text.lower() in crop_keywords:
                entities["crops"].append(token.text)
            if token.text.lower() in metric_keywords:
                entities["metrics"].append(token.text)

        print(f"Extracted entities: {entities}")  # Debug line
        return entities
