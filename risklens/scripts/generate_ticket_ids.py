"""Standalone utility mirroring backend/app/utils/id_generator.py, for scripting/testing."""
import datetime, random


def generate_ticket_id() -> str:
    year = datetime.datetime.utcnow().year
    suffix = random.randint(10000, 99999)
    return f"RL-{year}-{suffix}"


if __name__ == "__main__":
    print(generate_ticket_id())
