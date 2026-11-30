Feature: Movie Ticket Booking

Scenario: Successful booking
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 2 tickets
  Then the booking is successful
  And 18 seats remain available

Scenario: Boundary of successful booking
  Given a movie has 3 available seats
  And a customer is 13 years old
  When the customer books 3 tickets
  Then the booking is successful
  And 0 seats remain available

Scenario: Underage customer
  Given a movie has 20 available seats
  And a customer is 11 years old
  When the customer books 1 ticket
  Then the booking fails with "Customer does not meet age requirement"
  And 20 seats remain available

Scenario: Invalid ticket quantity
  Given a movie has 20 available seats
  And a customer is 18 years old
  When the customer books -1 tickets
  Then the booking fails with "Invalid ticket quantity"
  And 20 seats remain available

Scenario: Insufficient seats
  Given a movie has 2 available seats
  And a customer is 18 years old
  When the customer books 10 tickets
  Then the booking fails with "Not enough seats available"
  And 2 seats remain available

Scenario: Sold out movie
  Given a movie has 0 available seats
  And a customer is 18 years old
  When the customer books 1 ticket
  Then the booking fails with "Movie sold out"
  And 0 seats remain available
