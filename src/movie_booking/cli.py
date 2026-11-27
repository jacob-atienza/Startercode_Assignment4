# src/movie_booking/cli.py
import argparse
from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("movie_title", type=str)
    parser.add_argument("available_seats", type=int)
    parser.add_argument("customer_name", type=str)
    parser.add_argument("customer_age", type=int)
    parser.add_argument("ticket_quantity", type=int)
    args = parser.parse_args()
    movie = Movie(args.movie_title, args.available_seats)
    customer = Customer(args.customer_name, args.customer_age)
    booking_system = BookingSystem()
    result = booking_system.book_ticket(booking_system, customer, movie, args.ticket_quantity)
    print(result)

