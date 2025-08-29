def print_slanted_box(height, width):
  """Prints a hollow, slanted box pattern."""
  # Loop through each row from top to bottom
  for i in range(1, height + 1):
    # 1. Print the leading spaces for the slant
    print(" " * (height - i), end="")

    # 2. Print the hollow box part
    for j in range(1, width + 1):
      # Check if the position is on the border
      if i == 1 or i == height or j == 1 or j == width:
        print("*", end=" ")
      else:
        print(" ", end=" ")
    
    # Move to the next line
    print()

# Example usage
print_slanted_box(height=5, width=7)