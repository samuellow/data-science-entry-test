def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """

    """
    ### Notes
    Not specified whether a numeric string also qualifies as numeric so these
    values will be processed (except scientific notation).
    Only support int, float other than the above.
    Type is preserved, e.g. when either x or y is not integer, but precision
    may be slightly lost, without further enhancement.
    """

    def convert(value):
        if isinstance(value, int) or isinstance(value, float):
            return value
        elif isinstance(value, str):
            try:
                v = float(value)
                return int(v) if v.is_integer() else v
            except ValueError:
                pass
        return None

    # Convert numeric strings to int or float
    x = convert(x)
    y = convert(y)
    if x is None or y is None:
        return -1
    else:
        xt = type(x)
        yt = type(y)
        x = x + y
        y = xt(x - y)
        x = yt(x - y)
        # Multiplication/division works as well but may need to check for
        # division by zero
        # x = x * y
        # y = xt(x / y)
        # x = yt(x / y)
        print(f"{x} {y}")
        return


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17
print(swap("Apple", 10))
# two integers
swap(9, 17)
swap(0, -1)
# one integer, one float
swap(23.4, -6)
# two floats
swap(33.5, -67.8)
# numeric string
swap("-53", 33.2)
swap("3.14", 55)
swap("2.78", "-56.77")
