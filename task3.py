# def place_order(customer, discount=0, *items, **options):
#     total = sum(items) * (1 - discount)
#     return {
#         "customer":  customer,
#         "items":     items,
#         "total": total,
#         "options": options,
#     }
# result = place_order(
#     "Anabel",
#     0.1,
#     30, 15, 5,
#     gift_wrap=True,
#     note="birthday"
# )
# print(result)



##A FUNCTION THAT JOINS WORDS INTO A SENTENCE
# def sentence(*words):
#     return " ".join(words)

# print(sentence("I", "hate", "eating", "food"))





#A FUNCTION THAT FINDS THE LARGEST NUMBER
# def biggest(*nums):
#     return max(nums)

# print(biggest(4,9,6,3,7))


#
# def transfer(amount, currency, *recipients, **meta):
#     total = amount * len(recipients)
#     names = ", ".join(recipients)
#     return {
#         "send_to": names,
#         "total": f"{total} {currency}",
#         "meta": meta
#     }

# print(transfer(50, "NGN", "Grace", "Ade", ref= "rent" , urgent=True))





# def student(gradepoints, units, *students, **status):
#     total_grade_points = sum(gradepoints)
#     total_credit_units = sum(units)
#     GPA = total_grade_points/ total_credit_units
#     names = " ".join(students)
#     return {
#         "names_of_student": names,
#         "GPA": GPA,
#         "status": status

#     }
# print(student([5,4,6,4,3,5,4],[2,3,4,2,3,5,1], "Bolaji", passed=True))







# def notify(user, channel="email", *messages, **settings):
#     combined = " | ".join(messages)
#     return {
#         "to": user,
#         "via": channel,
#         "body": combined,
#         "settings": settings
#     }

# print(notify("ada", "sms", "Login alert", "New device", urgent=True, retry=3))




# def book_trip(destination, class_="economy", *passengers, **options):
#     pax = ", ".join(passengers)
#     cost = 200 if class_ == "economy" else 500
#     total = cost * len(passengers)
#     return {
#         "to": destination,
#         "pax": pax,
#         "total": f"${total}",
#         **options}

# print(book_trip("Abuja", "business", "jane", "Ana", window=True, meal="vegan"))



def book_ticket(movie, price=10, *seats, **perks):
    total = price * len(seats)
    seat_list = ", ".join(seats)
    return f"{movie} | seats: {seat_list} | total: ${total} | {perks}"

print(book_ticket("Dune", 12, "A1", "A2", "A3", vip=True, popcorn=True))



