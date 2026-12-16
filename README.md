# Booking.com Scraper API

Scrape Booking.com with a JSON API. This repo has working Python examples for DataGuru's Booking.com scraper APIs: Booking.com Hotel Details and Booking.com Hotel Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Booking.com APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Booking.com Hotel Details](#booking-com-hotel-details) | Get a Booking.com property from its URL, including description, address, star rating, review scores and featured reviews, facilities, house rules, photos, room types and, for given dates, the available offers with prices. | $0.0022 | [https://dataguru.cc/apis/booking-hotel-details/](https://dataguru.cc/apis/booking-hotel-details/) |
| [Booking.com Hotel Search](#booking-com-hotel-search) | Search Booking.com for a destination and stay dates and get matching properties with prices for the stay, review scores, star ratings, locations, photos, room types and cancellation terms. | $0.0012 | [https://dataguru.cc/apis/booking-hotel-search/](https://dataguru.cc/apis/booking-hotel-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/booking-scraper-api.git
cd booking-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py booking-hotel-details
```

## Examples

Every example covers all 2 Booking.com APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O booking-com.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Booking.com Hotel Details

Get a Booking.com property from its URL, including description, address, star rating, review scores and featured reviews, facilities, house rules, photos, room types and, for given dates, the available offers with prices.

- Endpoint: `POST https://api.dataguru.cc/api/v1/booking/hotels/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/booking-hotel-details/
- Documentation: https://dataguru.cc/documentation/booking-hotel-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Optional check-in date (YYYY-MM-DD) to get room offers and prices. |
| `checkout` | string | no | Optional checkout date (YYYY-MM-DD). Defaults to one night after check-in. |
| `currency` | string | no | Three-letter currency code for prices (default USD). |
| `hotel_url` | string | yes | Full Booking.com hotel URL (e.g. https://www.booking.com/hotel/sg/marina-bay-sands.html). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `rooms` | integer | no | Number of rooms (default 1). |

**Response fields:** `hotel_id`, `name`, `url`, `property_type`, `star_rating`, `brands`, `description`, `address`, `latitude`, `longitude`, `reviews`, `popular_facilities`, `highlights`, `photos`, `house_rules`, `fine_print`, `languages_spoken`, `meals`, `hotel_currency`, `rooms`, `stay`, `offers`, `lowest_price`, `time_taken`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/booking/hotels/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hotel_url": "https://www.booking.com/hotel/sg/marina-bay-sands.html"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "hotel_id": "280149",
  "name": "The Savoy",
  "url": "https://www.booking.com/hotel/gb/the-savoy.html",
  "property_type": "Hotel",
  "star_rating": 5,
  "brands": [
    "Fairmont Hotels & Resorts"
  ],
  "description": "Originally opened in 1889, the world-famous Savoy Hotel is located on the banks of the Thames and less than 5 minutes' walk from The British Museum and The Royal Opera House. The hotel was once visited by the likes of Sir Winston Churchill, Frank Sinatra and Katherine Hepburn. Perfectly located in heart of the exciting city of London, The Savoy is only 5 minutes’ walk from Covent Garden, the…",
  "address": {
    "full": "Strand, Westminster Borough, London, WC2R 0EU, United Kingdom",
    "short": "Strand, Westminster Borough, London",
    "city": "London",
    "postal_code": "WC2R 0EU",
    "country": "UK",
    "country_code": "gb"
  },
  "latitude": 51.510298307498935,
  "longitude": -0.12086033821105956,
  "reviews": {
    "score": 9.4,
    "score_word": "Wonderful",
    "count": 1376,
    "subscores": [
      {
        "name": "Staff",
        "key": "hotel_staff",
        "score": 9.7,
        "count": 1360
      },
      {
        "name": "Facilities",
        "key": "hotel_services",
        "score": 9.5,
        "count": 1363
      }
    ],
    "featured_reviews": [
      {
        "review_id": "5346963309",
        "guest_name": "Marius",
        "guest_country": "ZA",
        "score": 9.0,
        "title": "From the collection at the airport, the drive to the hotel, the reception and rooms are perfect",
        "positive": "Breakfast very good. Room amenities excellent. Beautiful and very clean carpets, which is normally something hotels struggle with. An amazing bath which easily fit 2 people!",
        "negative": "Absolutely nothing negative about this hotel.",
        "date": "2026-09-27",
        "traveller_type": "young couple",
        "room_type": "Luxury King Room"
      },
      {
        "review_id": "5292373875",
        "guest_name": "Cale",
        "guest_country": "US",
        "score": 10.0,
        "title": "Quite possibly the best hotel experience we have ever had",
        "positive": "The staff went out of the way to care for us. Truly exceptional service. And the facilities are amazing. We could have slept in that bed for 20 hours.",
        "negative": "Nothing—no notes!",
        "date": "2026-05-27",
        "traveller_type": "young couple",
        "room_type": "Superior Queen Room"
      }
    ]
  },
  "popular_facilities": [
    "Indoor swimming pool",
    "Internet",
    "Parking",
    "Family rooms",
    "Spa and wellness center"
  ],
  "highlights": [
    {
      "name": "Wellness",
      "details": [
        "Spa and wellness center",
        "Massage",
        "Sauna",
        "Steam room"
      ]
    },
    {
      "name": "Pet-friendly",
      "details": [
        "Pets welcome",
        "Fees may apply",
        "Pet basket",
        "Pet bowls"
      ]
    },
    {
      "name": "Accessibility",
      "details": [
        "Wheelchair accessible",
        "Lowered sink",
        "Raised toilet",
        "Toilet with grab rails"
      ]
    }
  ],
  "photos": [
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947653820.jpg?k=a986d17426c51f554d533c2888ac68927caa63190365d0a1267f1492aa79bc0b&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253177.jpg?k=ba4e9cfd87920ca2454b3c646344fc3d6195c8917a07cbf4f29df0bab33da4eb&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253178.jpg?k=d6b23203144ab93db94188993069c9bcb6a81b59e20b407cdb44428c9792b49b&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253183.jpg?k=03d3e5cc391c9868b829984b1684754c3e95eb1083ebce5aae630c60e4f50b2a&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253182.jpg?k=c17621825f99f43a1698dc82ee8e55f508ef159d835348e2705a3132debc35ce&o="
  ],
  "house_rules": {
    "checkin_from": "3:00 PM",
    "checkin_until": "",
    "checkout_from": "",
    "checkout_until": "12:00 PM",
    "min_checkin_age": 18,
    "pets": "yes",
    "children_allowed": true,
    "cribs_allowed": true,
    "extra_beds_allowed": true,
    "accepted_cards": [
      "American Express",
      "Visa",
      "Euro/Mastercard",
      "Maestro",
      "No creditcards accepted, only cash"
    ]
  },
  "fine_print": [
    "Guests are required to show a photo ID and credit card upon check-in. Please note that all Special Requests are subject to availability and additional charges may apply.",
    "Please inform The Savoy of your expected arrival time in advance. You can use the Special Requests box when booking, or contact the property directly using the contact details in your confirmation.",
    "Guests under the age of 18 can only check in with a parent or official guardian."
  ],
  "languages_spoken": [
    "ar",
    "bg",
    "cs",
    "da",
    "de"
  ],
  "meals": [
    {
      "type": "breakfast",
      "price": "$57.87",
      "style": [],
      "cuisine": [
        "Continental",
        "Full English/Irish"
      ],
      "score": 9.5
    }
  ],
  "hotel_currency": "GBP",
  "rooms": [
    {
      "room_id": "28014918",
      "name": "One-Bedroom River View Suite",
      "description": "These large, one-bedroom suites offer unrivaled, panoramic views of the River Thames from both the sitting room and bedroom. Decorated in elegant Edwardian style, the suites offer a separate sitting room, large bedroom with private bathroom, entrance foyer and guest cloakroom. Retaining much of their original character, no two suites are the same. The spacious, luxurious marble bathrooms all…",
      "size_m2": 80,
      "bed_options": [
        "1 extra large double bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253213.jpg?k=65dca4771168828f3ee30744550bbe818f1bc0144ad3f8fe9c89f062456e12c2&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253136.jpg?k=8bff4d335c0e70da48dfdb0bc573610ee74074f4ad3fd038b21e50b8cc26893f&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253214.jpg?k=3bb7e69af5a923284566480a66314e01d4c0ec97463ebce1f1d5b272f8bbdd82&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253139.jpg?k=c878d50510f822fbf4e5f0aaaa63a2867fc55d97384edf28296da2e5909cf58e&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/694897688.jpg?k=e45ee1f3a91dfbd6a0947bc22b0da92e118b5a1902d095351b8bf1ef6215be57&o="
      ],
      "amenities": [
        "Safety deposit box",
        "Air conditioning",
        "Iron",
        "Ironing facilities",
        "Heating"
      ]
    },
    {
      "room_id": "28014930",
      "name": "Suite",
      "description": "This air-conditioned suite is comprised of a flat-screen TV with satellite channels, a private bathroom as well as a terrace with river views. The unit has 2 beds.",
      "size_m2": 42,
      "bed_options": [
        "2 extra large double bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253190.jpg?k=32ac99b167c6e25b5f37f2956f92d18b89fe494391e8c1845e051872319ce6be&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253188.jpg?k=fa4694a6abcc062376c4bcaf974ba059c3f16af63e7a0431c02265b6a6b91acf&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253193.jpg?k=8b3108e3a53721021490c98a32527da01ce8b279059d8a1b9ff2b0a9437f1a57&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253192.jpg?k=c1910dbad87f8e4e1fdbb0187fbdbfdead2fc0656ce9da70ef540c98dd2795fc&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253195.jpg?k=a62b05af268c30277d93c94139417386aa7e96387daa9a94d964a0d8763ac20e&o="
      ],
      "amenities": [
        "Safety deposit box",
        "Air conditioning",
        "Iron",
        "Ironing facilities",
        "Heating"
      ]
    },
    {
      "room_id": "28014931",
      "name": "Suite with River View",
      "description": "Featuring free toiletries and bathrobes, this suite includes a private bathroom with a bath, a shower and a hairdryer. The air-conditioned suite features a flat-screen TV with satellite channels, a minibar, a tea and coffee maker, a seating area as well as river views.",
      "size_m2": 45,
      "bed_options": [
        "1 extra large double bed, 1 sofa bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253169.jpg?k=0082b7facf4a3f4e036705f87412cbd5c796da161db84675bcd4ef46a6fa9fe5&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253170.jpg?k=5a3c592987c25fd0f10330a3fce2e54f3190be9559a00cf4e64992446c57b47a&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253165.jpg?k=c0859e3c83fb6a20806543558189cfe40bf07bd361b4a2367bcac65f02f1b33b&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253171.jpg?k=43efc1469d9fad649a69e37a12bf6e932ed66393701b320e07ca8545fbe87b81&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/694897688.jpg?k=e45ee1f3a91dfbd6a0947bc22b0da92e118b5a1902d095351b8bf1ef6215be57&o="
      ],
      "amenities": [
        "Safety deposit box",
        "Air conditioning",
        "Iron",
        "Ironing facilities",
        "Heating"
      ]
    }
  ],
  "time_taken": 10.31,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Booking.com Hotel Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Booking.com Hotel Search

Search Booking.com for a destination and stay dates and get matching properties with prices for the stay, review scores, star ratings, locations, photos, room types and cancellation terms.

- Endpoint: `POST https://api.dataguru.cc/api/v1/booking/hotels/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/booking-hotel-search/
- Documentation: https://dataguru.cc/documentation/booking-hotel-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Check-in date (YYYY-MM-DD). Defaults to 14 days from today. |
| `checkout` | string | no | Checkout date (YYYY-MM-DD). Defaults to one night after check-in; stays up to 30 nights. |
| `currency` | string | no | Three-letter currency code for prices (default USD). |
| `limit` | integer | no | Maximum number of properties to return (1-100). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore", "Paris" or "Times Square, New York". |
| `rooms` | integer | no | Number of rooms (default 1). |

**Response fields:** `search_parameters`, `destination`, `heading`, `total_results`, `returned_results`, `time_taken`, `properties`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/booking/hotels/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Singapore"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "search_parameters": {
    "query": "Singapore",
    "checkin": "2026-12-29",
    "checkout": "2026-12-30",
    "nights": 1,
    "adults": 2,
    "rooms": 1,
    "currency": "USD",
    "location": "US",
    "limit": 25,
    "url": "https://www.booking.com/searchresults.html?ss=Singapore&checkin=2026-12-29&checkout=2026-12-30&group_adults=2&no_rooms=1&group_children=0&lang=en-us&selected_currency=USD"
  },
  "destination": {
    "name": "Singapore",
    "breadcrumbs": [
      "Singapore",
      "Singapore"
    ],
    "dest_id": "-73635",
    "dest_type": "CITY"
  },
  "heading": "Singapore: 425 properties found",
  "total_results": 425,
  "returned_results": 25,
  "properties": [
    {
      "position": 4,
      "hotel_id": "5998811",
      "name": "The Clan Hotel Singapore by Far East Hospitality",
      "url": "https://www.booking.com/hotel/sg/the-clan-singapore.html",
      "property_type_id": 204,
      "star_rating": 5,
      "review_score": 9.0,
      "review_score_word": "Wonderful",
      "review_count": 4950,
      "secondary_score": {
        "name": "Location",
        "score": 9.7
      },
      "address": "10 Cross Street",
      "city": "Singapore",
      "country_code": "sg",
      "display_location": "Downtown Singapore, Singapore",
      "distance_from_center": "0.6 miles from downtown",
      "public_transport": "Telok Ayer station is within 50 yards",
      "beach_distance": "",
      "latitude": 1.282487,
      "longitude": 103.849051,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/306215211.jpg?k=a5f7d4ea09586e4963469f17c544a41b8763dab65c76c1b2596e90271a611c3b&o=",
      "price": {
        "total": 225.77,
        "total_formatted": "$225.77",
        "per_night": 203.64,
        "per_night_formatted": "$203.64",
        "currency": "USD",
        "original_total": 318.28,
        "original_total_formatted": "$318.28",
        "excluded_charges": 21.91,
        "excluded_charges_formatted": "$21.91",
        "hotel_currency_total": 293.39,
        "hotel_currency": "SGD",
        "discounts": [
          {
            "name": "Late Escape Deal",
            "amount": "$42.97"
          },
          {
            "name": "Genius discount",
            "amount": "$31.83"
          }
        ]
      },
      "rooms": [
        "Deluxe Room"
      ],
      "free_cancellation": false,
      "free_cancellation_until": null,
      "no_prepayment": false,
      "meal_plan": "",
      "availability_message": "",
      "sold_out": false,
      "badges": [
        "HFC_ROOFTOP_POOL",
        "HFC_BEACH_CHAIRS_LOUNGERS",
        "HFC_ROOMSERVICE"
      ],
      "preferred_partner": true,
      "sponsored": false
    },
    {
      "position": 10,
      "hotel_id": "9027866",
      "name": "QT Singapore",
      "url": "https://www.booking.com/hotel/sg/telegraph-singapore.html",
      "property_type_id": 204,
      "star_rating": 5,
      "review_score": 9.0,
      "review_score_word": "Wonderful",
      "review_count": 1468,
      "secondary_score": {
        "name": "Location",
        "score": 9.7
      },
      "address": "35 Robinson Road",
      "city": "Singapore",
      "country_code": "sg",
      "display_location": "Marina Bay, Singapore",
      "distance_from_center": "0.7 miles from downtown",
      "public_transport": "Telok Ayer station is within 350 yards",
      "beach_distance": "",
      "latitude": 1.279973,
      "longitude": 103.849728,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/601170671.jpg?k=efd4d5bc94d94251470451875978709dbea7da7ea6e7aa5ef5df1a7e59d8423c&o=",
      "price": {
        "total": 366.95,
        "total_formatted": "$366.95",
        "per_night": 333.59,
        "per_night_formatted": "$333.59",
        "currency": "USD",
        "original_total": 431.7,
        "original_total_formatted": "$431.70",
        "excluded_charges": 33.03,
        "excluded_charges_formatted": "$33.03",
        "hotel_currency_total": 476.85,
        "hotel_currency": "SGD",
        "discounts": [
          {
            "name": "Bonus savings",
            "amount": "$64.76"
          }
        ]
      },
      "rooms": [
        "QT King"
      ],
      "free_cancellation": true,
      "free_cancellation_until": "2026-12-27T16:00:00Z",
      "no_prepayment": false,
      "meal_plan": "",
      "availability_message": "",
      "sold_out": false,
      "badges": [
        "HFC_ROOFTOP_POOL",
        "HFC_BEACH_CHAIRS_LOUNGERS",
        "HFC_ROOMSERVICE",
        "HFC_AIRPORT_SHUTTLE"
      ],
      "preferred_partner": true,
      "sponsored": false
    },
    {
      "position": 25,
      "hotel_id": "571241",
      "name": "Holiday Inn Express Singapore Orchard Road by IHG",
      "url": "https://www.booking.com/hotel/sg/holiday-inn-express-singapore-orchard-road.html",
      "property_type_id": 204,
      "star_rating": 4,
      "review_score": 8.4,
      "review_score_word": "Very Good",
      "review_count": 1570,
      "secondary_score": {
        "name": "Location",
        "score": 9.5
      },
      "address": "20 Bideford Road",
      "city": "Singapore",
      "country_code": "sg",
      "display_location": "Orchard, Singapore",
      "distance_from_center": "1.4 miles from downtown",
      "public_transport": "Somerset station is within 450 yards",
      "beach_distance": "",
      "latitude": 1.3034465008724745,
      "longitude": 103.83671700954437,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/632017226.jpg?k=198413e3bebc81558f61ade54c8c7be2873a6fd63bad5a73a6aeec27999ea87d&o=",
      "price": {
        "total": 183.86,
        "total_formatted": "$183.86",
        "per_night": 167.14,
        "per_night_formatted": "$167.14",
        "currency": "USD",
        "original_total": null,
        "original_total_formatted": "",
        "excluded_charges": 16.55,
        "excluded_charges_formatted": "$16.55",
        "hotel_currency_total": 238.92,
        "hotel_currency": "SGD",
        "discounts": []
      },
      "rooms": [
        "Standard Queen Room - Free Breakfast"
      ],
      "free_cancellation": false,
      "free_cancellation_until": null,
      "no_prepayment": false,
      "meal_plan": "Breakfast included",
      "availability_message": "We have 6 left at this price",
      "sold_out": false,
      "badges": [
        "HFC_LUGGAGE_STORAGE",
        "HFC_GARDEN",
        "HFC_TWENTY_FOUR_HOUR_FRONT_DESK"
      ],
      "preferred_partner": true,
      "sponsored": false
    }
  ],
  "time_taken": 11.08,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Booking.com Hotel Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
