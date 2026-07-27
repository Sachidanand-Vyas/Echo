import random
from datetime import datetime


def generate_ticket(username):

    ticket_no = f"ECHO-{username[:3].upper()}-{random.randint(100,999)}"

    today = datetime.now().strftime("%d %b %Y")

    venues = [
        "Your Headphones",
        "Spotify Arena",
        "Anywhere You Listen",
        "Echo Stage"
    ]

    zones = [
        "VIP",
        "Front Row",
        "Backstage",
        "Artist Pass",
        "Golden Circle",
        "Pit Access"
    ]

    return {
        "ticket_no": ticket_no,
        "today": today,
        "venue": random.choice(venues),
        "zone": random.choice(zones)
    }