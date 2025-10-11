shopping = ["milk", "bread", "eggs", "chocolate", "water", "coffee"]


for index, product in enumerate(shopping):
    if product == "chocolate":
        print("Omine czekolade")
        continue
    if product == "coffee":
        print("Mam kawe")
        break

    print(f"Numer {index}, product {product}")

