import itertools
import random
# import libraries for permutations and randomness
# Your array
arr = [72, 89, 95, 100, 68]

# Step 1: Generate all permutations (superposition idea)
perms = list(itertools.permutations(arr))

print(f"Total permutations: {len(perms)}")
# prints how many permutations were generated
# len(perms) this counts the total number of permutations

# Step 2: Quantum interference (simulated)
# In real quantum sort, interference amplifies the sorted order.
# Here we just "collapse" directly to the sorted permutation.

sorted_arr = sorted(arr)
# sorted(arr) → sorts the array into ascending order using Python’s built-in sorting function.  
# Assigns the result to sorted_arr.

print("Quantum collapse result:", sorted_arr)
#Prints the final sorted array.