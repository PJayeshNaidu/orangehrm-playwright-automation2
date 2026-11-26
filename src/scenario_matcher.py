import re

STOPWORDS = {
    "a","an","the","is","are","was","were","be","been","being",
    "to","of","in","on","at","for","from","with","by","about",
    "into","over","after","before","between","during","without",
}


def load_keywords(path):
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read().lower()
    except:
        return []

    words = re.findall(r"[a-zA-Z]+", text)
    return [w for w in words if w not in STOPWORDS]


def extract_best_segment(journey, keywords):

    best_segment = []
    best_score = -1
    best_length = float("inf")

    journey_lower = [p.lower() for p in journey]

    for i in range(len(journey)):
        for j in range(i + 1, len(journey) + 1):

            segment = journey_lower[i:j]
            score = 0

            for page in segment:
                for k in keywords:
                    if k in page:
                        score += 1

            # bonus if first page matches keyword
            if segment and any(k in segment[0] for k in keywords):
                score += 1

            # bonus if last page matches keyword
            if segment and any(k in segment[-1] for k in keywords):
                score += 1

            seg_len = len(segment)

            if (
                score > best_score or
                (score == best_score and seg_len < best_length)
            ):
                best_score = score
                best_length = seg_len
                best_segment = journey[i:j]

    return best_segment, best_score


def select_best_journey(journeys, scenario_file):

    if not journeys:
        return []

    keywords = load_keywords(scenario_file)

    if not keywords:
        return max(journeys, key=len)

    best_segment = []
    best_score = -1
    best_length = float("inf")

    for j in journeys:

        segment, score = extract_best_segment(j, keywords)

        seg_len = len(segment)

        if (
            score > best_score or
            (score == best_score and seg_len < best_length)
        ):
            best_score = score
            best_length = seg_len
            best_segment = segment

    return best_segment