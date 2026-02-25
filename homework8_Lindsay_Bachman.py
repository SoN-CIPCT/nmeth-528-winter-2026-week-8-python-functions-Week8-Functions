def make_sandwich(*ingredients):
    print("\nMaking a sandwich with the following ingredients:")
    for ingredient in ingredients:
        print(f"  - {ingredient}")
    print(f"Your sandwich with {len(ingredients)} ingredient(s) is being prepared!")


make_sandwich("turkey", "lettuce", "tomato", "mayo")
make_sandwich("ham", "swiss cheese")
