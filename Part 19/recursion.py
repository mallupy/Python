# variable scope

x = 100

def add(y):
    global x
    x = y
    print(f"x in function {x}")

# add(20)
# print(f"x out of function {x}")

# legb
# local enclosed global builtin

def len(x):
    return 100

# print(len([1000, 2000, 3000]))



# recursion

def fun(n):
    if n == 0:
        return
    print(n)
    fun(n-1)


# fun(10)

'''

fun(10)
    10
    fun(9)
        9
        fun(8)
            8
            fun(7)
                7
                fun(6)
                    6
                    fun(5)
                        5
                        fun(4)
                            4
                            fun(3)
                                3
                                fun(2)
                                    2
                                    fun(1)
                                        1
                                        fun(0)

'''


