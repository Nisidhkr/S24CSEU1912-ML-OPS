"Is this order usable?"


def is_valid_order(order):
    "True if the order passes every rule."

    # Check that distance is greater than 0
    if order["distance_km"] <= 0:
        return False

    # Check that preparation time is 0 or more
    if order["prep_time_min"] < 0:
        return False

    # Check that traffic level is only 1, 2, or 3
    if order["traffic_level"] not in (1, 2, 3):
        return False

    # Check that rain is only 0 or 1
    if order["rain"] not in (0, 1):
        return False

    # If all four checks pass, the order is valid
    return True
