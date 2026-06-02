numbers = [43,89,33,11,88,11,9,2,6,7,89,11,15,11,2,6,11,7,11]

def calc_mean(numbers):
    total = 0
    for num in numbers:
        total = total + num
    mean = total/ len(numbers)
    return mean

def calc_median(numbers):
    arranged_num = sorted(numbers)
    n = len(arranged_num)
    middle = n // 2

    if n % 2 == 0:
        median = (arranged_num[middle-1] + arranged_num[middle]) / 2
    else:
        median = (arranged_num[middle])
    return median

def calc_mode(numbers):     #count how many times a number appears
    frequency = {}
    for num in numbers:
        if num in frequency:
            frequency[num] = frequency[num] + 1
        else:
            frequency[num] = 1
    
    highest_count = 0       #find the highest count
    for i in frequency.values():
        if i > highest_count:
            highest_count = i

    mode = []   #collecting all the numbers with the highest cout
    for num, i in frequency.items():
        if i == highest_count:
            mode.append(num)
    return mode

print("Numbers:",  numbers)
print("Mean:  ", calc_mean(numbers))
print("Median:  ", calc_median(numbers))
print("Mode:  ", calc_mode(numbers))


