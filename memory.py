"""
Memory System - Stores and retrieves past interactions (Improved)
"""

import json
from datetime import datetime
from typing import List, Dict, Optional

STOPWORDS = {
    "what", "is", "are", "was", "were", "the", "a", "an",
    "and", "or", "to", "of", "in", "on", "for", "with",
    "okay", "ok", "tell", "me", "about"
}


class Memory:
    def __init__(self, storage_file="memory_storage.json"):
        self.storage_file = storage_file
        self.interactions = []
        self._load_memory()

    def _load_memory(self):
        try:
            with open(self.storage_file, "r") as f:
                self.interactions = json.load(f)
        except FileNotFoundError:
            self.interactions = []

    def _save_memory(self):
        with open(self.storage_file, "w") as f:
            json.dump(self.interactions, f, indent=2)

    def store_interaction(self, query: str, answer: str, context: Dict = None):
        self.interactions.append({
            "query": query,
            "answer": answer,
            "timestamp": datetime.now().isoformat(),
            "context": context or {}
        })
        self._save_memory()

    def _tokenize(self, text: str) -> set:
        return {
            w for w in text.lower().split()
            if w not in STOPWORDS and len(w) > 2
        }

    def search_similar(self, query: str, threshold: float = 0.6) -> Optional[Dict]:
        """
        Find a genuinely similar past query.
        Uses filtered keyword overlap.
        """
        if not self.interactions:
            return None

        query_tokens = self._tokenize(query)
        if not query_tokens:
            return None

        best_match = None
        best_score = 0.0

        for interaction in self.interactions:
            past_tokens = self._tokenize(interaction["query"])

            if not past_tokens:
                continue

            intersection = query_tokens & past_tokens
            union = query_tokens | past_tokens

            similarity = len(intersection) / len(union)

            if similarity > best_score:
                best_score = similarity
                best_match = interaction

        if best_score >= threshold:
            return {
                "interaction": best_match,
                "similarity": round(best_score, 2)
            }

        return None

    def get_all_history(self) -> List[Dict]:
        return self.interactions

    def clear_memory(self):
        self.interactions = []
        self._save_memory()