# CHANGES.md

## Major Issues Identified
- SQL Injection vulnerabilities using string interpolation
- Plaintext passwords stored in DB
- No input validation or error handling
- Poor project structure (everything in one file)
- Insecure and unclear APIs

## Changes Made
- Split code into routes, models, db, and utils for better structure
- Used `bcrypt` to hash passwords securely
- Replaced raw SQL strings with parameterized queries
- Used `jsonify` and status codes for responses
- Added email validation
- Used Flask Blueprints to manage routes

## Trade-offs / Assumptions
- Used SQLite for simplicity as in the original project
- Did not implement JWT-based auth due to time constraints

## With More Time
- Add user registration/login with JWT tokens
- Write full unit tests for all endpoints
- Add pagination, filtering, rate limiting
- Use Flask-Migrate for DB management

## AI Tools Used

- Used **ChatGPT** for:
  - Understanding and structuring the Flask application (as I primarily work with Django)
  - Identifying security vulnerabilities (like SQL injection, plaintext passwords)
  - Rewriting legacy code using Flask best practices
  - Creating folder structure, validation logic, and API blueprint

- I primarily have experience with **Django**, so I referred to ChatGPT for guidance on how to structure and implement a secure and clean Flask-based REST API.

- I manually reviewed and tested the AI-suggested code to ensure it fits the project and learned Flask concepts in the process.

