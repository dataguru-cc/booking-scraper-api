# Booking.com Scraper API

Scrape Booking.com with a JSON API. This repo has working Python examples for DataGuru's Booking.com scraper APIs: Booking.com Hotel Details and Booking.com Hotel Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Booking.com APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Booking.com Hotel Details](#booking-com-hotel-details) | Get a Booking.com property from its URL, including description, address, star rating, review scores and featured reviews, facilities, house rules, photos, room types and, for given dates, the available offers with prices. | $0.0008 | [https://dataguru.cc/apis/booking-hotel-details/](https://dataguru.cc/apis/booking-hotel-details/) |
| [Booking.com Hotel Search](#booking-com-hotel-search) | Search Booking.com for a destination and stay dates and get matching properties with prices for the stay, review scores, star ratings, locations, photos, room types and cancellation terms. | $0.0029 | [https://dataguru.cc/apis/booking-hotel-search/](https://dataguru.cc/apis/booking-hotel-search/) |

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
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/booking-hotel-details/
- Documentation: https://dataguru.cc/documentation/booking-hotel-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Optional check-in date (YYYY-MM-DD) to get room offers and prices. |
| `checkout` | string | no | Optional checkout date (YYYY-MM-DD). Defaults to one night after check-in. |
| `children` | integer | no | Number of children (0-10), e.g. 2. Give each child's age in children_ages. |
| `children_ages` | string | no | Age of each child from 0 to 17, comma-separated (e.g. 6,10). One age per child; prices are for this party. |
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
  "hotel_id": "8473698",
  "name": "Ibis Paris Gare Montparnasse Catalogne",
  "url": "https://www.booking.com/hotel/fr/ibis-paris-gare-montparnasse-catalogne.html",
  "property_type": "Hotel",
  "star_rating": 3,
  "brands": [
    "ibis"
  ],
  "description": "Ideally set in the 14th arr. District of Paris, Ibis Paris Gare Montparnasse Catalogne is located 1.9 miles from Paris Expo – Porte de Versailles, 2.1 miles from Rodin Museum and 2.5 miles from Orsay Museum. With a bar, the 3-star hotel has air-conditioned rooms with free WiFi, each with a private bathroom. Private parking is available on site. At the hotel, rooms have a closet. The rooms include…",
  "address": {
    "full": "11 Rue Du Texel, 14th arr., 75014 Paris, France",
    "short": "11 Rue Du Texel, 14th arr., Paris",
    "city": "Paris",
    "postal_code": "75014",
    "country": "France",
    "country_code": "fr"
  },
  "latitude": 48.8368205,
  "longitude": 2.3178964,
  "reviews": {
    "score": 8.6,
    "score_word": "Excellent",
    "count": 5358,
    "subscores": [
      {
        "name": "Staff",
        "key": "hotel_staff",
        "score": 9.2,
        "count": 5279
      },
      {
        "name": "Facilities",
        "key": "hotel_services",
        "score": 8.4,
        "count": 5280
      }
    ],
    "featured_reviews": [
      {
        "review_id": "5364052869",
        "guest_name": "Maralgua",
        "guest_country": "MN",
        "score": 8.0,
        "title": "I've enjoyed my stay. It's in my recommendation list now.",
        "positive": "The room was clean and comfy, loved the breakfast. And I'd like to thank the staff always being able to help, especially Ms Mathilda and the person who worked from 5th to 6th of November.",
        "negative": "",
        "date": "2026-11-20",
        "traveller_type": "solo traveller",
        "room_type": "Standard Double Room"
      },
      {
        "review_id": "5357585116",
        "guest_name": "Saleh",
        "guest_country": "SA",
        "score": 10.0,
        "title": "Wonderful stay with amazing staff!",
        "positive": "Wonderful stay! The hotel was clean and comfortable. Special thanks to Mathilde and Chloé for their kindness, professionalism, and amazing hospitality. They made us feel truly welcome. Highly recommended!",
        "negative": "Nothing, everything was great!",
        "date": "2026-10-27",
        "traveller_type": "young couple",
        "room_type": "Superior Queen Room with Balcony"
      }
    ]
  },
  "popular_facilities": [
    "Family rooms",
    "Air conditioning",
    "Parking",
    "24-hour front desk",
    "Breakfast in the room"
  ],
  "highlights": [
    {
      "name": "Good breakfast",
      "details": [
        "Continental",
        "American"
      ]
    },
    {
      "name": "Family friendly",
      "details": [
        "Family rooms",
        "Flat-screen TV",
        "Air conditioning",
        "Board games/Puzzles"
      ]
    },
    {
      "name": "Parking",
      "details": [
        "Parking garage",
        "Electric charging",
        "Accessible"
      ]
    }
  ],
  "photos": [
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714093.jpg?k=43a6da5bbfc78cdc7903a696bd546396ebc3e77c986e9a75e94558da9edab4ef&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714100.jpg?k=faecc20986604b44d487c3aceaf4e815088c40c22620227cfa42242f711a9b4c&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714103.jpg?k=9d1ae536cb6f03a8e624139e19f8418cd63b01f0c36813838457dc86e96ba368&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714104.jpg?k=732c5cc10fa1c0dd0f5305ff102bd4d87cc69ac747fde11804fd707d2a80eb55&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714107.jpg?k=e2a1d414df34586cc8abb45f9c360da103fe0f127c1b6206e09187ad0ebe87df&o="
  ],
  "house_rules": {
    "checkin_from": "4:00 PM",
    "checkin_until": "",
    "checkout_from": "",
    "checkout_until": "12:00 PM",
    "min_checkin_age": null,
    "pets": "yes",
    "children_allowed": true,
    "cribs_allowed": false,
    "extra_beds_allowed": false,
    "accepted_cards": [
      "American Express",
      "Visa",
      "Euro/Mastercard",
      "No creditcards accepted, only cash"
    ]
  },
  "fine_print": [],
  "languages_spoken": [
    "en",
    "es",
    "fr",
    "uk"
  ],
  "meals": [
    {
      "type": "breakfast",
      "price": "€ 13.90",
      "style": [
        "Buffet",
        "Breakfast to go"
      ],
      "cuisine": [
        "Continental",
        "American"
      ],
      "score": 7.7
    }
  ],
  "hotel_currency": "EUR",
  "rooms": [
    {
      "room_id": "847369801",
      "name": "Standard Double Room",
      "description": "The double room offers air conditioning, soundproof walls, as well as a private bathroom featuring a shower and a hairdryer. The double room features a flat-screen TV, a wardrobe, a carpeted floor and heating. The unit offers 1 bed.",
      "size_m2": 15,
      "bed_options": [
        "1 double bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714100.jpg?k=faecc20986604b44d487c3aceaf4e815088c40c22620227cfa42242f711a9b4c&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714103.jpg?k=9d1ae536cb6f03a8e624139e19f8418cd63b01f0c36813838457dc86e96ba368&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714104.jpg?k=732c5cc10fa1c0dd0f5305ff102bd4d87cc69ac747fde11804fd707d2a80eb55&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714107.jpg?k=e2a1d414df34586cc8abb45f9c360da103fe0f127c1b6206e09187ad0ebe87df&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714109.jpg?k=17dfaede61e23d275967811021cb30865e1265e2fd8aa0d2d408e17ac4a7f3e9&o="
      ],
      "amenities": [
        "Air conditioning",
        "Heating",
        "Carpeted",
        "Soundproofing",
        "Clothes rack"
      ]
    },
    {
      "room_id": "847369802",
      "name": "Superior Queen Room with Balcony",
      "description": "The double room provides air conditioning, soundproof walls, as well as a private bathroom featuring a shower and a hairdryer. Boasting a balcony, this double room also features a wardrobe, heating and a flat-screen TV. The unit offers 1 bed.",
      "size_m2": 15,
      "bed_options": [
        "1 double bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714107.jpg?k=e2a1d414df34586cc8abb45f9c360da103fe0f127c1b6206e09187ad0ebe87df&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714110.jpg?k=4988cd38852ed83a46f69b83165d4337f8ca06f7143cc7323a909f35bf202aa5&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714111.jpg?k=07a21e86b71ad7de104e03697e3ca05ba717c4e6203a5f225f1f8048c66a50f8&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714116.jpg?k=a051f0aca6526c53244857dde85997db429dd1421c633dc52127b603842f2c16&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714108.jpg?k=77645e6823dfa75a49ac04aef61f9a5e193d0255de48667b270637dc8bd04401&o="
      ],
      "amenities": [
        "Air conditioning",
        "Heating",
        "Soundproofing",
        "Clothes rack",
        "Socket near the bed"
      ]
    },
    {
      "room_id": "847369804",
      "name": "Triple Room with One Double and One Sofa Bed",
      "description": "The triple room features air conditioning, soundproof walls, as well as a private bathroom boasting a shower and a hairdryer. The triple room offers a wardrobe, a sofa, a carpeted floor, heating, as well as a flat-screen TV. The unit has 2 beds.",
      "size_m2": 15,
      "bed_options": [
        "1 double bed, 1 sofa bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714103.jpg?k=9d1ae536cb6f03a8e624139e19f8418cd63b01f0c36813838457dc86e96ba368&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714120.jpg?k=50a15c18e53594880b767936760945afba4846403721b5c636f8b7b6bfc561a4&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714108.jpg?k=77645e6823dfa75a49ac04aef61f9a5e193d0255de48667b270637dc8bd04401&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714122.jpg?k=13a6826a68e82e924b81064dedd885b439505478e77d1d68b75205013bf5c4e0&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714119.jpg?k=c4ceabf0b22fd82245dbf0cb8b7f32ce1ddcc92a2bec03b52d9ae28faec42209&o="
      ],
      "amenities": [
        "Air conditioning",
        "Heating",
        "Carpeted",
        "Soundproofing",
        "Clothes rack"
      ]
    }
  ],
  "stay": {
    "checkin": "2027-01-15",
    "checkout": "2027-01-17",
    "nights": 2,
    "sold_out": false,
    "adults": 2,
    "children": 2,
    "children_ages": [
      6,
      10
    ],
    "rooms": 1
  },
  "offers": [
    {
      "block_id": "847369803_376291928_2_1_133040906960896",
      "room_id": "847369803",
      "room_name": "Standard Family Suite with Two Connecting Rooms",
      "max_guests": 4,
      "max_adults": 2,
      "max_children": 2,
      "price": {
        "total": 779.55,
        "total_formatted": "€ 779.55",
        "currency": "EUR",
        "original_total": null,
        "original_total_formatted": "",
        "per_night": 389.77
      },
      "conditions": [
        "Guests: Max adults: 2, Max children: 2",
        "Good breakfast included",
        "Free cancellation before January 15, 2027",
        "No prepayment needed – pay at the property"
      ],
      "free_cancellation": true,
      "breakfast_included": true,
      "no_prepayment": true,
      "rooms_available": 7,
      "fits_party": true
    },
    {
      "block_id": "847369801_376291928_1_1_66520453480448",
      "room_id": "847369801",
      "room_name": "Standard Double Room",
      "max_guests": 2,
      "max_adults": 1,
      "max_children": 1,
      "price": {
        "total": 317.14,
        "total_formatted": "€ 317.14",
        "currency": "EUR",
        "original_total": 373.1,
        "original_total_formatted": "€ 373.10",
        "per_night": 158.57
      },
      "conditions": [
        "Guests: Max adults: 1, Max children: 1",
        "Good breakfast included",
        "Free cancellation before January 15, 2027",
        "No prepayment needed – pay at the property"
      ],
      "free_cancellation": true,
      "breakfast_included": true,
      "no_prepayment": true,
      "rooms_available": 7,
      "fits_party": false
    },
    {
      "block_id": "847369805_376291928_1_1_66520453480448",
      "room_id": "847369805",
      "room_name": "Standard Room with Two Single Beds",
      "max_guests": 2,
      "max_adults": 1,
      "max_children": 1,
      "price": {
        "total": 317.14,
        "total_formatted": "€ 317.14",
        "currency": "EUR",
        "original_total": 373.1,
        "original_total_formatted": "€ 373.10",
        "per_night": 158.57
      },
      "conditions": [
        "Guests: Max adults: 1, Max children: 1",
        "Good breakfast included",
        "Free cancellation before January 15, 2027",
        "No prepayment needed – pay at the property"
      ],
      "free_cancellation": true,
      "breakfast_included": true,
      "no_prepayment": true,
      "rooms_available": 7,
      "fits_party": false
    }
  ],
  "lowest_price": 779.55,
  "time_taken": 2.87,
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
- Price: $0.0029 per request ($2.90 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/booking-hotel-search/
- Documentation: https://dataguru.cc/documentation/booking-hotel-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Check-in date (YYYY-MM-DD). Defaults to 14 days from today. |
| `checkout` | string | no | Checkout date (YYYY-MM-DD). Defaults to one night after check-in; stays up to 30 nights. |
| `children` | integer | no | Number of children (0-10), e.g. 2. Give each child's age in children_ages. |
| `children_ages` | string | no | Age of each child from 0 to 17, comma-separated (e.g. 6,10). One age per child; prices are for this party. |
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
    "query": "Paris",
    "checkin": "2027-01-15",
    "checkout": "2027-01-17",
    "nights": 2,
    "adults": 2,
    "children": 2,
    "children_ages": [
      6,
      10
    ],
    "rooms": 1,
    "currency": "EUR",
    "location": "US",
    "limit": 25,
    "url": "https://www.booking.com/searchresults.html?ss=Paris&checkin=2027-01-15&checkout=2027-01-17&group_adults=2&no_rooms=1&group_children=2&age=6&age=10&lang=en-us&selected_currency=EUR"
  },
  "destination": {
    "name": "Paris",
    "breadcrumbs": [
      "France",
      "Ile de France",
      "Paris"
    ],
    "dest_id": "-1456928",
    "dest_type": "CITY"
  },
  "heading": "Paris: 3,479 properties found",
  "total_results": 3479,
  "returned_results": 25,
  "properties": [
    {
      "position": 1,
      "hotel_id": "8473698",
      "name": "Ibis Paris Gare Montparnasse Catalogne",
      "url": "https://www.booking.com/hotel/fr/ibis-paris-gare-montparnasse-catalogne.html",
      "property_type_id": 204,
      "star_rating": 3,
      "review_score": 8.6,
      "review_score_word": "Excellent",
      "review_count": 5358,
      "secondary_score": null,
      "address": "11 Rue Du Texel",
      "city": "Paris",
      "country_code": "fr",
      "display_location": "14th arr., Paris",
      "distance_from_center": "2.1 miles from downtown",
      "public_transport": "Pernety station is within 400 yards",
      "beach_distance": "",
      "latitude": 48.8368205,
      "longitude": 2.3178964,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/947714093.jpg?k=43a6da5bbfc78cdc7903a696bd546396ebc3e77c986e9a75e94558da9edab4ef&o=",
      "price": {
        "total": 779.55,
        "total_formatted": "€ 779.55",
        "per_night": 389.77,
        "per_night_formatted": "€ 389.77",
        "currency": "EUR",
        "original_total": null,
        "original_total_formatted": "",
        "excluded_charges": 22.12,
        "excluded_charges_formatted": "€ 22.12",
        "hotel_currency_total": null,
        "hotel_currency": "",
        "discounts": []
      },
      "rooms": [
        "Standard Family Suite with Two Connecting Rooms"
      ],
      "free_cancellation": true,
      "free_cancellation_until": "2027-01-14T23:00:00Z",
      "no_prepayment": true,
      "meal_plan": "Breakfast included",
      "availability_message": "",
      "sold_out": false,
      "badges": [],
      "preferred_partner": true,
      "sponsored": false
    },
    {
      "position": 24,
      "hotel_id": "488614",
      "name": "Hôtel Océanic - Grands Magasins",
      "url": "https://www.booking.com/hotel/fr/ha-tel-oca-c-anic.html",
      "property_type_id": 204,
      "star_rating": 3,
      "review_score": 8.7,
      "review_score_word": "Excellent",
      "review_count": 1405,
      "secondary_score": {
        "name": "Location",
        "score": 9.5
      },
      "address": "17 rue de la Pépinière",
      "city": "Paris",
      "country_code": "fr",
      "display_location": "8th arr., Paris",
      "distance_from_center": "1.8 miles from downtown",
      "public_transport": "Saint-Augustin station is within 200 yards",
      "beach_distance": "",
      "latitude": 48.875037124415954,
      "longitude": 2.3223651945590973,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/776427373.jpg?k=fb8f3fdbbbbd65de37330f67106a027fda3b4c962d6a6ece6c924fda4419b060&o=",
      "price": {
        "total": 483.73,
        "total_formatted": "€ 483.73",
        "per_night": 241.87,
        "per_night_formatted": "€ 241.87",
        "currency": "EUR",
        "original_total": 569.09,
        "original_total_formatted": "€ 569.09",
        "excluded_charges": 70.49,
        "excluded_charges_formatted": "€ 70.49",
        "hotel_currency_total": null,
        "hotel_currency": "",
        "discounts": [
          {
            "name": "Bonus savings",
            "amount": "€ 85.36"
          }
        ]
      },
      "rooms": [
        "Superior Room"
      ],
      "free_cancellation": true,
      "free_cancellation_until": "2027-01-12T23:00:00Z",
      "no_prepayment": true,
      "meal_plan": "",
      "availability_message": "",
      "sold_out": false,
      "badges": [
        "HFC_FAMILY_ROOMS",
        "HFC_AIRCONDITIONING",
        "HFC_TWENTY_FOUR_HOUR_FRONT_DESK",
        "HFC_BREAKFAST_IN_THE_ROOM"
      ],
      "preferred_partner": true,
      "sponsored": false
    },
    {
      "position": 25,
      "hotel_id": "54487",
      "name": "Hotel De Suede Saint Germain",
      "url": "https://www.booking.com/hotel/fr/de-suede-saint-germain.html",
      "property_type_id": 204,
      "star_rating": 4,
      "review_score": 8.3,
      "review_score_word": "Very Good",
      "review_count": 1453,
      "secondary_score": null,
      "address": "31 Rue Vaneau",
      "city": "Paris",
      "country_code": "fr",
      "display_location": "7th arr., Paris",
      "distance_from_center": "1.5 miles from downtown",
      "public_transport": "Saint-François-Xavier station is within 450 yards",
      "beach_distance": "",
      "latitude": 48.85256849460968,
      "longitude": 2.3191170394420624,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/171315993.jpg?k=c9a0ef91d2120ef84b4aa94fa4f165f5f5d13de679702c31741fccd1c3f00ed6&o=",
      "price": {
        "total": 650.91,
        "total_formatted": "€ 650.91",
        "per_night": 325.45,
        "per_night_formatted": "€ 325.45",
        "currency": "EUR",
        "original_total": 813.64,
        "original_total_formatted": "€ 813.64",
        "excluded_charges": 98.89,
        "excluded_charges_formatted": "€ 98.89",
        "hotel_currency_total": null,
        "hotel_currency": "",
        "discounts": [
          {
            "name": "Early 2027 Deal",
            "amount": "€ 162.73"
          }
        ]
      },
      "rooms": [
        "Quadruple Room"
      ],
      "free_cancellation": true,
      "free_cancellation_until": "2027-01-12T23:00:00Z",
      "no_prepayment": false,
      "meal_plan": "",
      "availability_message": "",
      "sold_out": false,
      "badges": [
        "HFC_FAMILY_ROOMS",
        "HFC_AIRCONDITIONING",
        "HFC_TWENTY_FOUR_HOUR_FRONT_DESK",
        "HFC_BREAKFAST_IN_THE_ROOM"
      ],
      "preferred_partner": true,
      "sponsored": false
    }
  ],
  "time_taken": 3.28,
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
