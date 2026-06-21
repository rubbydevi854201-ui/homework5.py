set_A1 = {'blue', 'green'}
set_A2 = {'blue', 'yellow'}
diff_A = set_A1.symmetric_difference(set_A2)

print("--- Example A ---")
print(f"Set 1: {set_A1}")
print(f"Set 2: {set_A2}")
print(f"Symmetric Difference: {diff_A}\n")


set_B1 = {1, 2, 3, 4, 5}
set_B2 = {1, 5, 6, 7, 8, 9}


diff_B = set_B1.symmetric_difference(set_B2)

print("--- Example B ---")
print(f"Set 1: {set_B1}")
print(f"Set 2: {set_B2}")
print(f"Symmetric Difference: {diff_B}")