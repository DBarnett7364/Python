def bakery():
    muffins = 10
    cupcakes = 10

    while True:
        order = input().strip().lower()  # read customer order

        if order == "0":  # stop condition
            break
        elif order == "muffin":
            if muffins > 0:
                muffins -= 1
            else:
                print("Out of stock")
        elif order == "cupcake":
            if cupcakes > 0:
                cupcakes -= 1
            else:
                print("Out of stock")
        else:
            print("Invalid input. Please enter 'muffin', 'cupcake', or '0'.")

    print(f"muffins: {muffins} cupcakes: {cupcakes}")


if __name__ == "__main__":
    bakery()
