import re


class AnswerValidator:

    def __init__(self, threshold=0.60):
        self.threshold = threshold

    def keyword_overlap(self, question: str, context: str):

        q = set(re.findall(r"\w+", question.lower()))
        c = set(re.findall(r"\w+", context.lower()))

        return len(q & c)

    def is_confident(self, question: str, results):

        if not results:
            return False

        best_score = results[0]["score"]

        context = "\n".join(r["text"] for r in results)

        overlap = self.keyword_overlap(question, context)

        return best_score >= self.threshold and overlap >= 2