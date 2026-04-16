# Movie Seat Booking System (LLD)

This project is a minimal **Low-Level Design (LLD)** implementation of a Movie Seat Booking System in Python, aligned with the kind of discussion typically expected in interviews.

It demonstrates core components like:
- domain models (`Theatre`, `Screen`, `Seat`, `Movie`, `Show`, `Booking`)
- service and repository layers
- temporary seat locking to reduce double booking
- payment strategy selection using factory + strategy pattern
- a concurrent booking simulation with threads

## Problem Statement

Design a system where:
- theatres have screens and seats
- movies are scheduled as shows
- users can search shows by movie
- users can book seats for a show
- seat booking should handle concurrency safely
- booking confirmation should go through a payment abstraction

## Tech Stack

- Python 3
- In-memory data storage (no external DB)
- In-memory lock provider (extensible to Redis provider)

## How To Run

From project root:

```bash
python3 main.py
```

The demo in `main.py` performs:
1. theatre/screen/seat/movie/show setup
2. show search by movie title
3. single-user seat booking + payment confirmation
4. concurrent booking simulation using `ThreadPoolExecutor`

## Project Structure

```text
MovieSeatBookingSystemLLD/
├── main.py
├── model/
├── service/
├── repository/
├── strategy/
│   ├── locking/
│   └── payment/
├── factory/
└── enums/
```

## Core Design

### Domain Models
- `Theatre` -> contains multiple `Screen`
- `Screen` -> contains multiple `Seat` (`RegularSeat`, `ReclinerSeat`)
- `Movie` -> movie details
- `Show` -> binds theatre + screen + movie + show timing
- `Booking` -> user, selected seats, payment type, status, amount

### Services
- `TheatreService`: create theatre, add screens, add seats
- `MovieService`: create/get movie
- `ShowService`: create show, search shows by movie title
- `BookingService`: create booking, validate lock ownership/expiry, confirm payment

### Repositories
In-memory repositories for each aggregate:
- `TheatreRepository`
- `MovieRepository`
- `ShowRepository`
- `BookingRepository`

### Locking Strategy
- `LockProvider` is an abstraction.
- `InMemoryLockProvider` is current implementation.
- lock key format: `showId:seatId`
- booking flow first acquires temporary locks on requested seats.

### Payment Strategy
- `PaymentStrategy` interface
- implementations:
  - `CardPaymentStrategy`
  - `UpiPaymentStrategy`
- `PaymentStrategyFactory` selects strategy based on `PaymentType`

## End-to-End Booking Flow

1. User selects seats for a show.
2. `BookingService.createBooking` tries lock on every requested seat.
3. If all locks succeed, booking is created with status `CREATED`.
4. `BookingService.confirmBooking` validates lock ownership and expiry.
5. Payment strategy is selected via factory and payment is executed.
6. Booking status is updated to `CONFIRMED`.

