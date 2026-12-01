from drivers.booking_driver import BookingDriver

# Scenario: Successful booking
# Given a movie has 20 available seats
# And a customer is 25 years old
# When the customer books 2 tickets
# Then the booking is successful
# And 18 seats remain available
def test_successful_booking():
    driver = BookingDriver()

    # Given
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_succeeded() == True
    assert driver.remaining_seats() == 18

# Scenario: Boundary of successful booking
# Given a movie has 3 available seats
# And a customer is 13 years old
# When the customer books 3 tickets
# Then the booking is successful
# And 0 seats remain available
def test_boundary_of_successful_booking():
    driver = BookingDriver()

    # Given
    driver.create_movie("Coraline", 3)
    driver.create_customer("Alice", 13)

    # When
    driver.book_tickets(3)

    # Then
    assert driver.booking_succeeded() == True
    assert driver.remaining_seats() == 0

# Scenario: Underage customer
# Given a movie has 20 available seats
# And a customer is 11 years old
# When the customer books 1 ticket
# Then the booking fails with "Customer does not meet age requirement"
# And 20 seats remain available
def test_underage_customer():
    driver = BookingDriver()

    # Given
    driver.create_movie("Coraline", 20)
    driver.create_customer("Alice", 11)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_succeeded() == False
    assert driver.booking_message() == "Customer does not meet age requirement"
    assert driver.remaining_seats() == 20

# Scenario: Invalid ticket quantity
# Given a movie has 20 available seats
# And a customer is 18 years old
# When the customer books -1 tickets
# Then the booking fails with "Invalid ticket quantity"
# And 20 seats remain available
def test_invalid_ticket_quantity():
    driver = BookingDriver()

    # Given
    driver.create_movie("Dr Strange", 20)
    driver.create_customer("Jake", 18)

    # When
    driver.book_tickets(-1)

    # Then
    assert driver.booking_succeeded() == False
    assert driver.booking_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20

# Scenario: Insufficient seats
# Given a movie has 2 available seats
# And a customer is 18 years old
# When the customer books 10 tickets
# Then the booking fails with "Not enough seats available"
# And 2 seats remain available
def test_insufficient_seats():
    driver = BookingDriver()

    # Given
    driver.create_movie("A Silent Voice", 2)
    driver.create_customer("Liv", 18)

    # When
    driver.book_tickets(10)

    # Then
    assert driver.booking_succeeded() == False
    assert driver.booking_message() == "Not enough seats available"
    assert driver.remaining_seats() == 2

# Scenario: Sold out movie
# Given a movie has 0 available seats
# And a customer is 18 years old
# When the customer books 1 ticket
# Then the booking fails with "Movie sold out"
# And 0 seats remain available
def test_sold_out_movie():
    driver = BookingDriver()

    # Given
    driver.create_movie("Obsession", 0)
    driver.create_customer("Sam", 18)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_succeeded() == False
    assert driver.booking_message() == "Movie sold out"
    assert driver.remaining_seats() == 0