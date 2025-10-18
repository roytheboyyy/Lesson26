n1 = [1,2,3]
n2 = [4,5,6]
result = map(lambda x,y: x+y, n1, n2)
print(list(result))

#using map
nums = [1,2,3,4,5]
def sq(n):
    return n*n
square = list(map(sq, nums))
print(square)