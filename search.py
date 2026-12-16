"""Small, accent-insensitive Vietnamese FAQ retriever."""
import json
from pathlib import Path
import re
import unicodedata

from sklearn.feature_extraction.text import TfidfVectorizer


def keywords(text):
    # Remove question fillers before folding accents (thẻ and thể differ).
    text = re.sub(r"\b(có thể|thế nào|bao nhiêu|làm sao|ở đâu)\b", " ", text.lower())
    stop = set("em minh toi ban xin duoc cho co khong nao la gi o dau sao nhu cach lam vay thu vien phai bi".split())
    return " ".join(w for w in normalize(text).split() if w not in stop)


def normalize(text):
    text = text.lower().replace("đ", "d").replace("wi-fi", "wifi")
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join(re.findall(r"[a-z0-9]+", text))


class Search:
    def __init__(self, threshold=0.35):
        self.threshold = threshold
        self.faq = json.loads(Path(__file__).with_name("faq.json").read_text(encoding="utf-8"))
        self.vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
        self.entries = [item for item in self.faq for _ in range(2)]
        documents = [keywords(item[field]) for item in self.faq for field in ("question", "alias")]
        self.word_sets = [set(doc.split()) for doc in documents]
        self.matrix = self.vectorizer.fit_transform(documents)

    def find(self, query):
        # TF-IDF vectors are L2-normalized, so their dot product is cosine similarity.
        terms = keywords(query).split()
        if not terms:
            return None, 0.0
        vector = self.vectorizer.transform([" ".join(terms)])
        scores = (self.matrix @ vector.T).toarray().ravel()
        top = int(scores.argmax())
        score = float(scores[top])
        # Terms outside the index vanish in TF-IDF. Check the best match directly.
        coverage = len(set(terms) & self.word_sets[top]) / len(set(terms))
        accepted = score >= self.threshold and coverage > 0.5
        return (self.entries[top] if accepted else None), score
