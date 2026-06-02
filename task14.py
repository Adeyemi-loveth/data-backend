##Task: Learn list comprehensions, dict comprehensions, generator expressions. Rewrite 5 loops as comprehensions
squares = []
for i in range(5):
    squares.append(i*i)

evens = []
for x in range(10):
    if x % 2 == 0: evens.append(x)

sq_dict = {}
for x in range(3): sq_dict[x] = x*x
sq_dict = {x: x*x for x in range(3)}

flat = []
matrix = [
    [1, 2, 3], [4, 5, 6],[7, 8, 9] ]
for row in matrix: 
    for val in row: flat.append(val)
flat = [val for row in matrix for val in row]

def get_logs():
    for i in range(100): yield f"Log {i}"
    logs = (f"Log {i}" for i in range(100))

print(squares)
print(evens)
print(sq_dict)
print(flat)
print(get_logs())