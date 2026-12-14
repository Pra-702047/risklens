"""Ticket ID generation -- human-readable, sortable IDs shown to citizens."""
import datetime, random


def generate_ticket_id() -> str:
    year = datetime.datetime.utcnow().year
    suffix = random.randint(10000, 99999)
    return f"RL-{year}-{suffix}"
