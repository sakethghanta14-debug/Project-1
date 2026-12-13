#define function to calcuate cube
def cube(number):
    return number*number*number

#Define a function which will run cube function f user enter a number is dvisable by 3
def by_three(number):
    if number %3 ==0:
        return cube(number)
    else:
        return False
    
#display result
print(by_three(9))
print(by_three(4))
