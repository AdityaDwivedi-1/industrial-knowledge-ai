class ConfidenceChecker:
    """
    Checks whether retrieved documents are relevant enough
    to send to the LLM.
    """

    THRESHOLD = 0.60

    @classmethod
    def is_confident(cls, results):

        if not results:
            return False

        highest_score = results[0]["score"]

        return highest_score >= cls.THRESHOLD