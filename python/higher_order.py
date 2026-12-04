def square(num):
    return num*num

def cube(num):
    return num*num*num

def operate(nums, operation):

    for i in nums:
        print(operation(i))


nums=[3, 5, 9]
operate(nums, square)
operate(nums, cube)

