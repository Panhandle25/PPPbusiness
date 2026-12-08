KEYWORDS = [
    "plumber",
    "plumbing",
    "water heater",
    "drain",
    "sewer",
    "tankless"
]

class LeadScorer:

    def score(self, text: str):
        score = 0

        text = text.lower()

        for keyword in KEYWORDS:
            if keyword in text:
                score += 10

        return score