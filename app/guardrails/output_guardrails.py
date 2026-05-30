class OutputGuardrails:

    def validate_response(self, answer, retrieved_docs):

        context = " ".join(

            [
                doc["content"]
                for doc in retrieved_docs
            ]
        ).lower()

        answer_words = answer.lower().split()

        matched_words = 0

        for word in answer_words:

            if word in context:

                matched_words += 1

        grounding_score = matched_words / max(
            len(answer_words),
            1
        )

        if grounding_score < 0.30:

            return {

                "valid": False,

                "reason": "Low grounding score detected.",

                "grounding_score": grounding_score
            }

        return {

            "valid": True,

            "reason": None,

            "grounding_score": grounding_score
        }