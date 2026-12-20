# WAP to find the factorial of n 

def calc_fac(n) :
    fact = 1
    for i in range (1, n + 1) :
        fact *= i
    print(fact)

calc_fac(5)
    