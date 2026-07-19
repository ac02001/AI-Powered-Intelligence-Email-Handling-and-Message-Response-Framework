def safety_check(reply):
    blocked_words = ["refund", "legal", "guarantee"]

    for word in blocked_words:
        if word in reply.lower():
            return False

    return True