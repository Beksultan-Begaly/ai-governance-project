def requires_human_review(text: str) -> bool:
    keywords = [
        "loan",
        "credit",
        "mortgage",
        "investment",
        "approve payment",
        "financial decision",
        "fire employee",
        "medical diagnosis"
    ]

    return any(word in text.lower() for word in keywords)


def review_request(text: str) -> dict:
    if requires_human_review(text):
        return {
            "status": "PENDING_REVIEW",
            "message": "This request requires human review."
        }

    return {"status": "APPROVED"}