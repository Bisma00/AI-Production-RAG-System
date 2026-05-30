class QueryProcessor:

    def rewrite_query(self, query):

        rewritten_query = query.strip()

        return rewritten_query

    def expand_query(self, query):

        expansions = {

            "office timings": "working hours office schedule",

            "leave policy": "annual leave paid leave vacation policy",

            "remote work": "work from home hybrid work",

            "authentication": "login security access control"
        }

        expanded_query = query

        for key, value in expansions.items():

            if key in query.lower():

                expanded_query += " " + value

        return expanded_query

    def decompose_query(self, query):

        if "and" in query.lower():

            parts = query.split("and")

            return [
                part.strip()
                for part in parts
            ]

        return [query]

    def process_query(self, query):

        rewritten = self.rewrite_query(
            query
        )

        expanded = self.expand_query(
            rewritten
        )

        decomposed = self.decompose_query(
            expanded
        )

        return decomposed