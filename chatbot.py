import json, random, re
from pathlib import Path
from difflib import SequenceMatcher

class Chatbot:
    """Lightweight intent chatbot with fuzzy phrase matching and short-lived context."""
    def __init__(self, intents_path=None, seed=7):
        path = Path(intents_path) if intents_path else Path(__file__).with_name("intents.json")
        self.data = json.loads(path.read_text(encoding="utf-8"))
        self.intents = self.data["intents"]
        self.rng = random.Random(seed)
        self.history = []
        self.context = {}

    @staticmethod
    def normalize(text):
        text = (text or "").lower().strip()
        text = re.sub(r"[^a-z0-9\s']", " ", text)
        return re.sub(r"\s+", " ", text)

    def predict_intent(self, message):
        clean = self.normalize(message)
        if not clean:
            return None
        best_tag, best_score = None, 0.0
        padded = f" {clean} "
        for item in self.intents:
            for phrase in item["patterns"]:
                p = self.normalize(phrase)
                # Exact phrase, contained phrase, or typo-tolerant similarity.
                score = 1.0 if clean == p else (0.94 if f" {p} " in padded else SequenceMatcher(None, clean, p).ratio())
                if score > best_score:
                    best_tag, best_score = item["tag"], score
        return best_tag if best_score >= 0.68 else None

    def respond(self, message):
        clean = (message or "").strip()
        if not clean:
            answer = "Please enter a message so I can try to help."
            self.history.append({"role":"assistant","text":answer})
            return answer
        tag = self.predict_intent(clean)
        if self.context.get("awaiting") == "study_subject" and tag is None:
            answer = f"Got it — for {clean}, start with the core concepts, then practise with small questions."
            self.context.clear()
        elif tag == "study":
            answer = self.rng.choice(self._responses(tag))
            self.context["awaiting"] = "study_subject"
        elif tag:
            answer = self.rng.choice(self._responses(tag))
            if tag in ("goodbye",): self.context.clear()
        else:
            answer = "I'm not sure I understood that. Try asking about Python, projects, study tips, interviews, or career planning."
        self.history.append({"role":"user","text":clean})
        self.history.append({"role":"assistant","text":answer})
        return answer

    def _responses(self, tag):
        return next(x["responses"] for x in self.intents if x["tag"] == tag)

    def reset(self):
        self.history.clear()
        self.context.clear()
