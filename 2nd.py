cart = []
for i in range(5):
    product = input("Enter product name: ")
    cart.append(product)
print("\nShopping Cart Products:")
for item in cart:
    print(item)
remove_product = input("\nEnter product name to remove: ")
if remove_product in cart:
    cart.remove(remove_product)
    print("Product removed successfully")
else:
    print("Product not found in cart")

search_product = input("\nEnter product name to search: ")

if search_product in cart:
    print("Product is available in the cart")
else:
    print("Product is not available in the cart")

print("\nTotal products in cart:", len(cart))
