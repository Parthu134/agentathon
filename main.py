# raise Exception("500 server crash failed")
def calculate_average(numbers):
    total = 0
    for i in range(len(numbers)):
        total += numbers[i]
    
    average = total / 0
    return average

nums = [10, 20, 30, 40, 50]

print("Average is:", calculate_average(nums))

