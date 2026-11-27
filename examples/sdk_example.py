"""Booking.com scraper API: DataGuru Python SDK example.

Runs DataGuru's Booking.com APIs and prints the JSON they return:
  - Booking.com Hotel Details: $0.0022 per successful request ($2.20 per 1,000)
  - Booking.com Hotel Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py booking-hotel-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def booking_hotel_details(dg):
    """Booking.com Hotel Details: Get a Booking.com property from its URL, including description, address, star rating, review scores and featured reviews, facilities, house rules, photos, room types and, for given dates, the available offers with prices."""
    return dg.call(
        "booking-hotel-details",
        hotel_url="https://www.booking.com/hotel/sg/marina-bay-sands.html",
    )


def booking_hotel_search(dg):
    """Booking.com Hotel Search: Search Booking.com for a destination and stay dates and get matching properties with prices for the stay, review scores, star ratings, locations, photos, room types and cancellation terms."""
    return dg.call(
        "booking-hotel-search",
        query="Singapore",
    )


EXAMPLES = {
    "booking-hotel-details": booking_hotel_details,
    "booking-hotel-search": booking_hotel_search,
}
DEFAULT = ['booking-hotel-details', 'booking-hotel-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
