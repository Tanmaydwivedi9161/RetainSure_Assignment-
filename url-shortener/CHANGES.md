# CHANGES.MD

## AI Tools Used

- **ChatGPT**: Used for guidance on overall file structure, modularizing code, writing utility functions (`generate_short_code`, `is_valid_url`), setting up Flask routing, and handling edge cases.
- Suggestions and explanations were reviewed and adapted to fit the assignment's constraints (no database, no custom codes, no UI, etc).

## Implementation Approach

### Core Structure
The code is organized into the following files for separation of concerns:

- `app/main.py` – Contains the Flask app and routes for:
  - Health check
  - URL shortening (`POST /api/shorten`)
  - Redirection (`GET /<short_code>`)
  - Stats/analytics (`GET /api/stats/<short_code>`)

- `app/models.py` – Contains:
  - `URLRecord` class to store metadata
  - `URL_DB` dictionary acting as in-memory database

- `app/utils.py` – Contains utility functions:
  - `generate_short_code()` for random alphanumeric code
  - `is_valid_url()` for URL validation using regex

- `tests/test_basic.py` – Contains basic tests for:
  - Health check
  - Future tests to be added: URL shortening, redirection, analytics, error handling



## Future Considerations (Not Implemented)
- No persistent storage (data lost on restart)
- No rate limiting
- No authentication
- No user-facing web interface

## Time Taken
~2 hours 45 minutes

