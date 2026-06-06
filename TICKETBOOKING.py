

"""
==================================================
        EVENT TICKET BOOKING SYSTEM
==================================================

INSTRUCTIONS:
- Complete all the functions.
- Do NOT modify the main menu structure.
- You MUST use:
    * if / elif / else
    * while loop
    * try / except
    * datetime module
- Add comments to explain your logic.
"""

import datetime

# ===============================
# Initial Data (DO NOT MODIFY)
# ===============================
events = ["Concert", "Football Match", "Theater"]
prices = [50, 75, 40]
seats = [100, 40, 10]
StartSeats=[100, 40, 10]

total_revenue= 0


# ===============================
# Function 1: Show Events
# ===============================
def show_events():
    for i in range(len(events)):
        print(events[i],prices[i],seats[i])
        if  seats[i] < 5 : 
            print("⚠ Almost Sold Out!")





"""
    Display:
    - Event name
    - Ticket price
    - Remaining seats

    If seats are less than 5:
        print("⚠ Almost Sold Out!")
"""

    # TODO: Write your code here



# ===============================
# Function 2: Book Ticket
# ===============================
def book_ticket():
   
    try:
        name=str(input("name event: "))
        number=int(input("seats to book: "))
                
        for i in range(len(events)):
            if name in events:
                print ("event successfully found")
                k=events.index(name)
                if seats[k]<number:
                    print("not enough seats")
                    break
                else:
                    seats[k]=seats[k]-number
                    print("welcome")
                    print(prices[k]*number)
                    x = datetime.datetime.now()
                    print(x)
    

            else:
                print ("event name not found")

    
    except:
        print("invalid informations") 


    


    
        
            
"""
    Ask user:
    - Event name
    - Number of tickets

    Requirements:
    - Use try/except when converting input;
    - Prevent negative or zero numbers;
    - Check if event exists;
    - Check if enough seats are available;

    If successful:
    - Reduce seats;
    - Calculate total price;
    - Add to total_revenue;
    - Print booking time using datetime.now();
    """



    # TODO: Write your code here


# ===============================
# Function 3: Cancel Ticket
# ===============================
def cancel_ticket():
    try:
        name=str(input("name event: "))
        number=int(input("seats to cancel: "))
        if number<=0:
            print("try again without negative numbers")
        else:
            
            for i in range(len(events)):
                if name in events:
                    print ("event successfully found")
                    k=events.index(name)
                    seats[k]=seats[k]+number
                    print("ticket canceled")
                else:
                    print ("event name not found")
    except:
        print("invalid informations") 
    

    """
    Ask user:
    - Event name
    - Number of tickets to cancel

    Requirements:
    - Use try/except
    - Prevent negative numbers
    - Add seats back correctly
    """

    # TODO: Write your code here
    


# ===============================
# Function 4: Show Revenue
# ===============================
def show_revenue():
    totale=0
    for i in range(len(events)):
        totale+=(StartSeats[i]-seats[i])*prices[i]
    print(total_revenue)
    """
    Display total revenue.
    """

    # TODO: Write your code here
    


# ===============================
# Main Menu (DO NOT MODIFY)
# ===============================
def main():
    while True:
        print("\n===== EVENT BOOKING SYSTEM =====")
        print("1. Show Events")
        print("2. Book Ticket")
        print("3. Cancel Ticket")
        print("4. Show Total Revenue")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_events()
        elif choice == "2":
            book_ticket()
        elif choice == "3":
            cancel_ticket()
        elif choice == "4":
            show_revenue()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


# ===============================
# Run Program
# ===============================
if __name__ == "__main__":
    main()
