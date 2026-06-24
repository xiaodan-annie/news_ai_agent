IMPORTANT_KEYWORDS = {

    "nvidia": 5,
    "apple": 5,
    "microsoft": 5,
    "amazon": 5,
    "google": 5,

    "fed": 8,
    "federal reserve": 8,
    "interest rate": 8,
    "inflation": 8,
    "cpi": 8,
    "jobs": 6,

    "earnings": 6,
    "ipo": 5,
    "merger": 5,
    "acquisition": 5,

    "ai": 5,
    "chip": 5,

    "market": 3,
    "stocks": 3
}


def score_article(title, summary):

    text = (title + " " + summary).lower()

    score = 0

    for keyword, weight in IMPORTANT_KEYWORDS.items():

        if keyword in text:
            score += weight

    return score