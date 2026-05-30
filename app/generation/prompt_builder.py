class PromptBuilder:

    def build_prompt(self, query, retrieved_docs):

        context = "\n\n".join(

            [
                doc["content"]
                for doc in retrieved_docs
            ]
        )

        prompt = f"""
You are an enterprise AI assistant.

Answer ONLY using the provided context.

If the answer is not found in the context, say:
"I could not find relevant information in the provided documents."

Be concise, accurate, and professional.

Context:
{context}

Question:
{query}

Answer:
"""

        return prompt