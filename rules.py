MIN_PEOPLE = 2
MAX_PEOPLE = 6
MIN_TOTAL_SAR = 100


def can_create(people, total_sar):
    """Can a group order be created? Returns True or False."""
    if people < MIN_PEOPLE or people > MAX_PEOPLE:
        return False
    if total_sar < MIN_TOTAL_SAR:
        return False
    return True


def order_status(total_sar):
    """Special rule: below 100 SAR the order is on hold."""
    if total_sar >= MIN_TOTAL_SAR:
        return "ready"
    return "on_hold"
