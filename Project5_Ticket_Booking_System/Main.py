print("1. Bus Ticket Booking")
print("2. Train Ticket Booking")
print("3. Aeroplane Ticket Booking")
access = int(input("Which ticket do you want: "))

# BUS BOOKING SYSTEM
if access == 1:
    seat_status_bus = [0] * 45

# Display available seats first
    print("\n===== BUS SEATS =====")

    x = 1

    for i in range(9):

    # Left side - 2 seats
        for j in range(2):
            if seat_status_bus[x - 1]:
                print(f"{'B':<5}", end="")
            else:
                print(f"{x:<5}", end="")
            x += 1

    # Aisle
        print("     ", end="")

    # Right side - 3 seats
        for j in range(3):
            if seat_status_bus[x - 1]:
                print(f"{'B':<5}", end="")
            else:
                print(f"{x:<5}", end="")
            x += 1

        print()


# Number of seats to book
    no_of_seats = int(input("\nHow many seats do you want: "))

    choose_seats = []

# Booking seats
    for i in range(no_of_seats):

        seat = int(input("Enter seat number: "))

    # Check whether seat is already booked
        while seat_status_bus[seat - 1] == 1:
            print("Seat is already booked!")
            seat = int(input("Enter another seat number: "))

    # Book the seat
        seat_status_bus[seat - 1] = 1
        choose_seats.append(seat)

    print("\nSeats booked successfully!")


# Display updated bus
    print("\n===== UPDATED BUS SEATS =====")

    x = 1

    for i in range(9):

    # Left side - 2 seats
        for j in range(2):
            if seat_status_bus[x - 1]:
                print(f"{'B':<5}", end="")
            else:
                print(f"{x:<5}", end="")
            x += 1

    # Aisle
        print("     ", end="")

    # Right side - 3 seats
        for j in range(3):
            if seat_status_bus[x - 1]:
                print(f"{'B':<5}", end="")
            else:
                print(f"{x:<5}", end="")
            x += 1

        print()




# TRAIN BOOKING SYSTEM
elif access == 2:
    print("1. General coach")
    print("2. First AC coach")
    print("3. Second AC coach")
    print("4. Third AC coach")
    print("5. Sleeper coach")
    choose_coach = int(input("Which coach would you prefer: "))
    print(" ")


    seat_status_train = {
    1:{i: [0] * 25 for i in range(1, 4)},
    2:{i: [0] * 25 for i in range(1, 3)},
    3:{i: [0] * 25 for i in range(1, 3)},
    4:{i: [0] * 25 for i in range(1, 3)},
    5:{i: [0] * 25 for i in range(1, 4)}
    }

    def book_seat():
        no_of_seats = int(input("\nHow many seats do you want: "))
        
        choose_seats = []
        
        # Booking seats
        for i in range(no_of_seats):
            choose_coach_number = int(input("Enter coach number: "))
            seat = int(input("Enter seat number: "))
        
            # Check whether seat is already booked
            while seat_status_train[choose_coach][choose_coach_number][seat - 1] == 1:
                print("Seat is already booked!")
                choose_coach_number = int(input("Enter coach number: "))
                seat = int(input("Enter another seat number: "))
        
            # Book the seat
            seat_status_train[choose_coach][choose_coach_number][seat - 1] = 1
            choose_seats.append(seat)
        
        print("\nSeats booked successfully!")


# For General Coach 
    
    # Show Available Seats

    if choose_coach == 1:
        print("===== GENERAL COACH =====")
        for i in range(1, 4):
            print("===== ", i, "Coach =====")
            x = 1
            for j in range(5):
                for k in range(2):
                    print(f"{x :< 4}", end = "")
                    x += 1
                print(2*" ", end= " ")
                for k in range(3):
                    print(f"{x :< 4}", end= "")
                    x += 1
                print()

    # Call the book seat function

        book_seat()

    # Display updated train

        print("\n===== UPDATED TRAIN SEATS =====")

        for i in range(1, 4):
                print("===== ", i, "Coach =====")
                x = 1
                for j in range(5):
                    for k in range(2):
                        if seat_status_train[choose_coach][i][x - 1] == 1:
                            print(f"{"B":<5}", end = "")
                        else:
                            print(f"{x:<5}", end = "")
                        x += 1
                    print(2*"  ", end= " ")
                    for k in range(3):
                        if seat_status_train[choose_coach][i][x - 1] == 1:
                            print(f"{'B':<5}", end = "")
                        else:
                            print(f"{x:<5}", end = "")
                        x += 1
                    print()

    # For First AC Coach

    # Show Available seats

    elif choose_coach == 2:
        print("===== FIRST AC COACH =====")
        for i in range(1, 3):
            print("===== ", i, "Coach =====")
            x = 1
            for j in range(5):
                for k in range(2):
                    print(f"{x :< 4}", end = "")
                    x += 1
                print(2*" ", end= " ")
                for k in range(3):
                    print(f"{x :< 4}", end= "")
                    x += 1
                print()

    # Call The Seat Booking System

        book_seat()

        # display updated train

        print("\n===== UPDATED TRAIN SEATS =====")
        
        for i in range(1, 3):
            print("===== ", i, "Coach =====")
            x = 1
            for j in range(5):
                for k in range(2):
                    if seat_status_train[choose_coach][i][x - 1] == 1:
                        print(f"{"B":<5}", end = "")
                    else:
                        print(f"{x:<5}", end = "")
                    x += 1
                print(2*"  ", end= " ")
                for k in range(3):
                    if seat_status_train[choose_coach][i][x - 1] == 1:
                        print(f"{'B':<5}", end = "")
                    else:
                        print(f"{x:<5}", end = "")
                    x += 1
                print()

    # for second ac coach

    # show available seats

    elif choose_coach == 3:
        print("===== SECOND AC COACH =====")
        for i in range(1, 3):
            print("===== ", i, "Coach =====")
            x = 1
            for j in range(5):
                for k in range(2):
                    print(f"{x :< 4}", end = "")
                    x += 1
                print(2*" ", end= " ")
                for k in range(3):
                    print(f"{x :< 4}", end= "")
                    x += 1
                print()

    # call seat booking function

        book_seat()

    # show updated train coach

        print("\n===== UPDATED TRAIN SEATS =====")
        
        for i in range(1, 3):
            print("===== ", i, "Coach =====")
            x = 1
            for j in range(5):
                for k in range(2):
                    if seat_status_train[choose_coach][i][x - 1] == 1:
                        print(f"{"B":<5}", end = "")
                    else:
                        print(f"{x:<5}", end = "")
                    x += 1
                print(2*"  ", end= " ")
                for k in range(3):
                    if seat_status_train[choose_coach][i][x - 1] == 1:
                        print(f"{'B':<5}", end = "")
                    else:
                        print(f"{x:<5}", end = "")
                    x += 1
                print()

    # for third ac coach

    # show available seats

    elif choose_coach == 4:
        print("===== THIRD AC COACH =====")
        for i in range(1, 3):
            print("===== ", i, "Coach =====")
            x = 1
            for j in range(5):
                for k in range(2):
                    print(f"{x :< 4}", end = "")
                    x += 1
                print(2*" ", end= " ")
                for k in range(3):
                    print(f"{x :< 4}", end= "")
                    x += 1
                print()

        # call seat booking function

        book_seat()

    # show updated train coach

        print("\n===== UPDATED TRAIN SEATS =====")
        
        for i in range(1, 3):
            print("===== ", i, "Coach =====")
            x = 1
            for j in range(5):
                for k in range(2):
                    if seat_status_train[choose_coach][i][x - 1] == 1:
                        print(f"{"B":<5}", end = "")
                    else:
                        print(f"{x:<5}", end = "")
                    x += 1
                print(2*"  ", end= " ")
                for k in range(3):
                    if seat_status_train[choose_coach][i][x - 1] == 1:
                        print(f"{'B':<5}", end = "")
                    else:
                        print(f"{x:<5}", end = "")
                    x += 1
                print()

    # for sleeper coach

    # show available seats

    elif choose_coach == 5:
        print("===== SLEEPER COACH =====")
        for i in range(1, 4):
            print("===== ", i, "Coach =====")
            x = 1
            for j in range(5):
                for k in range(2):
                    print(f"{x :< 4}", end = "")
                    x += 1
                print(2*" ", end= " ")
                for k in range(3):
                    print(f"{x :< 4}", end= "")
                    x += 1
                print()  

    # call seat booking function

        book_seat()

    # show updated train coach
    
        print("\n===== UPDATED TRAIN SEATS =====")
        
        for i in range(1, 4):
            print("===== ", i, "Coach =====")
            x = 1
            for j in range(5):
                for k in range(2):
                    if seat_status_train[choose_coach][i][x - 1] == 1:
                        print(f"{"B":<5}", end = "")
                    else:
                        print(f"{x:<5}", end = "")
                    x += 1
                print(2*"  ", end= " ")
                for k in range(3):
                    if seat_status_train[choose_coach][i][x - 1] == 1:
                        print(f"{'B':<5}", end = "")
                    else:
                        print(f"{x:<5}", end = "")
                    x += 1
                print()
    else:
        print("Invalid choice")



      
# AEROPLANE BOOKING SYSTEM          
elif access == 3:
    print("1. Economic class")
    print("2. Business class")
    print("3. Premium class")
    choose_class = int(input("Which class would you prefer: "))

    seat_status_plane = {
    1 : [0] * 36,
    2 : [0] * 24,
    3 : [0] * 24
    }

    def book_seat_plane():
        no_of_seats = int(input("\nNo. of seats do you want: "))

        choose_seats = []

        for i in range(no_of_seats):
            seat = int(input("Enter seat no.: "))

            while seat_status_plane[choose_class][seat - 1]:
                print("Seat Is Already Booked!")
                seat = int(input("Enter another seat no.: "))

            seat_status_plane[choose_class][seat - 1] = 1
            choose_seats.append(seat) 

        print("\nSeat Booked Successfully!")


# For Economic Class

# Show Available Seats

    if choose_class == 1:
        print("===== ECONOMIC CLASS =====")
        x = 1
        for i in range(6):
            for j in range(3):
                print(f"{x :< 4}", end = "")
                x += 1
            print(2*" ", end= " ")
            for j in range(3):
                print(f"{x :< 4}", end= "")
                x += 1
            print()

    # Call the book_seat_palne function

        book_seat_plane()

   # Show Updated Seats
        x = 1
        for i in range(6):
            for j in range(3):
                if seat_status_plane[choose_class][x - 1] == 1:
                    print(f"{'B':<4}", end = "")
                else:
                    print(f"{x:<4}", end= "")
                x += 1
            print(2*" ", end= " ")
            for j in range(3):
                if seat_status_plane[choose_class][x - 1] == 1:
                    print(f"{'B':<4}", end= "")
                else:
                    print(f"{x:<4}", end = "")
                x += 1
            print()



# For Business Class

# Show Available Seats

    elif choose_class == 2:
        print("===== BUSINESS CLASS =====")
        x = 1
        for i in range(4):
            for j in range(3):
                print(f"{x :< 4}", end = "")
                x += 1
            print(2*" ", end= " ")
            for j in range(3):
                print(f"{x :< 4}", end= "")
                x += 1
            print()

    # Call The Seat Booked Function

        book_seat_plane()

   # Show Updated Seats
        x = 1
        for i in range(4):
            for j in range(3):
                if seat_status_plane[choose_class][x - 1] == 1:
                    print(f"{'B':<4}", end = "")
                else:
                    print(f"{x:<4}", end= "")
                x += 1
            print(2*" ", end= " ")
            for j in range(3):
                if seat_status_plane[choose_class][x - 1] == 1:
                    print(f"{'B':<4}", end= "")
                else:
                    print(f"{x:<4}", end = "")
                x += 1
            print()


# For Premium Class

# Show Available Seats

    elif choose_class == 3:
        print("===== PREMIUM CLASS =====")
        x = 1
        for i in range(4):
            for j in range(3):
                print(f"{x :< 4}", end = "")
                x += 1
            print(2*" ", end= " ")
            for j in range(3):
                print(f"{x :< 4}", end= "")
                x += 1
            print()

    # Call The Seat Booked Function

        book_seat_plane()

   # Show Updated Seats

        x = 1
        for i in range(4):
            for j in range(3):
                if seat_status_plane[choose_class][x - 1] == 1:
                    print(f"{'B':<4}", end = "")
                else:
                    print(f"{x:<4}", end= "")
                x += 1
            print(2*" ", end= " ")
            for j in range(3):
                if seat_status_plane[choose_class][x - 1] == 1:
                    print(f"{'B':<4}", end= "")
                else:
                    print(f"{x:<4}", end = "")
                x += 1
            print()
    else:
        print("Invalid Choice")


else:
    print("Invalid choice")
    
