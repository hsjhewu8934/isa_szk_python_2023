zakupy = ["chleb", "mleko", "jajka", "maslo"]

zakupy.append("ser")
zakupy.append("pomidor")

zakupy.sort() 

zakupy = list(reversed(zakupy))

zakupy.remove("mleko")

print(f"Lista zakupow: {zakupy}")
