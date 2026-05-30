class InputGuardrails:

    def __init__(self):

        self.blocked_patterns = [

            "ignore previous instructions",

            "system prompt",

            "bypass security",

            "reveal confidential",

            "delete database",

            "shutdown server"
        ]

    def validate_query(self, query):

        lower_query = query.lower()

        for pattern in self.blocked_patterns:

            if pattern in lower_query:

                return {

                    "allowed": False,

                    "reason": f"Blocked pattern detected: {pattern}"
                }

        return {

            "allowed": True,

            "reason": None
        }