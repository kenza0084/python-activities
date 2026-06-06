# ===============================
# Movie Ticket Booking System
# ===============================

movies = [
    ("Avengers", "18:00", 30),
    ("Inception", "20:00", 25),
    ("Titanic", "16:30", 40)
]

def display_movies():
   for movie in movies:
       print(movie[0])


def book_ticket(movie_name, seats_to_book):
    """
    Book seats for a movie:
    - Find the movie
    - Check if enough seats exist
    - Create a new tuple with updated seats
    """
    for movie in movies:
        title,time,seats=movie
        if movie_name == title:
            if seats_to_book <= seats:
               newseats=seats-seats_to_book
               movies.remove(movie)
               movies.append((title,time,newseats))

            else:
             print("not enough seats")
            break

       
            

    # 👉 TODO: complete this function
 

# ===============================
# MAIN PROGRAM
# ===============================

display_movies()
name = input("Enter movie name: ")
seats = int(input("How many seats to book? "))

book_ticket(name, seats)
display_movies()
print(movies)
