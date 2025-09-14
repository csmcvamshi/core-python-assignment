def book_seat(booked, seat, total):
    if seat in booked:
        print("Seat", seat, "is already booked")
    elif seat < 1 or seat > total:
        print("Invalid seat number")
    else:
        booked.append(seat)
    return booked

def cancel_seat(booked, seat):
    if seat in booked:
        booked.remove(seat)
    else:
        print("Seat", seat, "is not booked")
    return booked

total_seats = int(input("total_seats = "))
booked_seats = eval(input("booked_seats = "))
book_seat_num = int(input("book_seat = "))
cancel_seat_num = int(input("cancel_seat = "))

booked_seats = book_seat(booked_seats, book_seat_num, total_seats)
booked_seats = cancel_seat(booked_seats, cancel_seat_num)

available = [i for i in range(1, total_seats+1) if i not in booked_seats]

print("Available seats:", available)
