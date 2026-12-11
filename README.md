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
  "hotel_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "property_type": "string",
  "star_rating": 0.0,
  "brands": [
    "string"
  ],
  "description": "string",
  "address": {
    "full": "string",
    "short": "string",
    "city": "string",
    "postal_code": "string",
    "country": "string",
    "country_code": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "reviews": {
    "score": 0.0,
    "score_word": "string",
    "count": 0,
    "subscores": [
      {
        "name": "string",
        "key": "string",
        "score": 0.0,
        "count": 0
      }
    ],
    "featured_reviews": [
      {
        "review_id": "1234567890",
        "guest_name": "string",
        "guest_country": "string",
        "score": 0.0,
        "title": "string",
        "positive": "string",
        "negative": "string",
        "date": "2026-01-01T12:00:00Z",
        "traveller_type": "string",
        "room_type": "string"
      }
    ]
  },
  "popular_facilities": [
    "string"
  ],
  "highlights": [
    {
      "name": "string",
      "details": [
        "string"
      ]
    }
  ],
  "photos": [
    "string"
  ],
  "house_rules": {
    "checkin_from": "string",
    "checkin_until": "string",
    "checkout_from": "string",
    "checkout_until": "string",
    "min_checkin_age": 0,
    "pets": "string",
    "children_allowed": false,
    "cribs_allowed": false,
    "extra_beds_allowed": false,
    "accepted_cards": [
      "string"
    ]
  },
  "fine_print": [
    "string"
  ],
  "languages_spoken": [
    "string"
  ],
  "meals": [
    {
      "type": "string",
      "price": "string",
      "style": [
        "string"
      ],
      "cuisine": [
        "string"
      ],
      "score": 0.0
    }
  ],
  "hotel_currency": "string",
  "rooms": [
    {
      "room_id": "1234567890",
      "name": "string",
      "description": "string",
      "size_m2": 0.0,
      "bed_options": [
        "string"
      ],
      "photos": [
        "string"
      ],
      "amenities": [
        "string"
      ]
    }
  ],
  "stay": {
    "checkin": "string",
    "checkout": "string",
    "nights": 0,
    "sold_out": false
  },
  "offers": [
    {
      "block_id": "1234567890",
      "room_id": "1234567890",
      "room_name": "string",
      "max_guests": 0,
      "price": {
        "total": 0.0,
        "total_formatted": "string",
        "currency": "USD",
        "original_total": 0.0,
        "original_total_formatted": "string",
        "per_night": 0.0
      },
      "conditions": [
        "string"
      ],
      "free_cancellation": false,
      "breakfast_included": false,
      "no_prepayment": false,
      "rooms_available": 0
    }
  ],
  "lowest_price": 0.0,
  "time_taken": 0.0,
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
    "query": "string",
    "checkin": "string",
    "checkout": "string",
    "nights": 0,
    "adults": 0,
    "rooms": 0,
    "currency": "USD",
    "location": "string",
    "limit": 0,
    "url": "https://example.com/..."
  },
  "destination": {
    "name": "string",
    "breadcrumbs": [
      "string"
    ],
    "dest_id": "1234567890",
    "dest_type": "string"
  },
  "heading": "string",
  "total_results": 0,
  "returned_results": 0,
  "time_taken": 0.0,
  "properties": [
    {
      "position": 0,
      "hotel_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "property_type_id": 0,
      "star_rating": 0.0,
      "review_score": 0.0,
      "review_score_word": "string",
      "review_count": 0,
      "secondary_score": {
        "name": "string",
        "score": 0.0
      },
      "address": "string",
      "city": "string",
      "country_code": "string",
      "display_location": "string",
      "distance_from_center": "string",
      "public_transport": "string",
      "beach_distance": "string",
      "latitude": 0.0,
      "longitude": 0.0,
      "main_photo": "string",
      "price": {
        "total": 0.0,
        "total_formatted": "string",
        "per_night": 0.0,
        "per_night_formatted": "string",
        "currency": "USD",
        "original_total": 0.0,
        "original_total_formatted": "string",
        "excluded_charges": 0.0,
        "excluded_charges_formatted": "string",
        "hotel_currency_total": 0.0,
        "hotel_currency": "string",
        "discounts": [
          {
            "name": "string",
            "amount": "string"
          }
        ]
      },
      "rooms": [
        "string"
      ],
      "free_cancellation": false,
      "free_cancellation_until": "string",
      "no_prepayment": false,
      "meal_plan": "string",
      "availability_message": "string",
      "sold_out": false,
      "badges": [
        "string"
      ],
      "preferred_partner": false,
      "sponsored": false
    }
  ],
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
