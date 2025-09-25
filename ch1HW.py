# Each pizza has 8 slices
slices_per_pizza = 8

# Input: ask how many slices each family member eats
p1 = int(input("Enter slices eaten by person 1: "))
p2 = int(input("Enter slices eaten by person 2: "))
p3 = int(input("Enter slices eaten by person 3: "))
p4 = int(input("Enter slices eaten by person 4: "))

# Processing
total_slices = p1 + p2 + p3 + p4
pizzas_needed = total_slices // slices_per_pizza + (1 if total_slices % slices_per_pizza != 0 else 0)
leftover = pizzas_needed * slices_per_pizza - total_slices

# Output
print("Pizzas needed:", pizzas_needed)
print("Leftover slices:", leftover)
