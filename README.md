# SQL Challenge - Solution

## Overview
This challenge required spinning up a containerized MySQL database and writing a script to query product information by ID.

## What's Included
- **example/**: A simplified implementation demonstrating basic functionality for team reference
- **src/**: A layered implementation using SQLAlchemy ORM (`database`, `models`, `repository`)
- **init.sql**: Database schema and sample data
- **docker-compose.yaml**: Docker configuration for MySQL container

## Solution Approach

### Basic Example (`example/`)
Quick reference implementation for team members. Suitable for rapid prototyping.

### Production Solution (`src/`)
Current implementation includes:
- **Layered structure**: Connection setup in `database.py`, entity mapping in `models.py`, and query logic in `repository.py`
- **ORM usage**: Uses SQLAlchemy `session.get(...)` instead of raw SQL in the main solution
- **Environment-driven database URL**: Loads credentials from `.env` via `python-dotenv`
- **Structured response example**: `src/__main__.py` builds a response-like object with status, timestamp, and payload

## Key Improvements Made
- Isolated database concerns to improve readability and maintainability
- Externalized connection parameters through environment variables
- Kept a simple entry point to demonstrate found/not-found product behavior

## Notes
- The current `src/__main__.py` uses a fixed product ID (`1`) and does not yet implement CLI input handling.
- A `requirements.txt` file is not present in this repository yet.
- Error handling is still minimal and can be expanded for production scenarios.