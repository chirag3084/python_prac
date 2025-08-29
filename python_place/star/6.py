# num = 5
# for i in range(1,num+1):
#     print(" " * (num - i ) + "* " * i)


def print_hollow_diamond(n):
    """Prints a hollow diamond of size n."""

    # Upper half of the diamond
    for i in range(1, n + 1):
        # Print leading spaces
        print(" " * (n - i),end="")
        # Print the first star
        print("*", end="")
        if i > 1:
            # Print spaces between stars
            print(" " * (2 * i - 3), end="")
            # Print the second star
            print("*", end="")
        # Move to the next line
        print()

    # # Lower half of the diamond
    for i in range(n - 1, 0, -1):
        # Print leading spaces
        print(" " * (n - i), end="")
        # Print the first star
        print("*", end="")
        if i > 1:
            # Print spaces between stars
            print(" " * (2 * i - 3), end="")
            # Print the second star
            print("*", end="")
        # Move to the next line
        print()

# Call the function with n=5 to generate the pattern
print_hollow_diamond(5)