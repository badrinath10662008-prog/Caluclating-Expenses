Budget = {"food":10000 , "travel":5000 , "clothes":3000 , "entertainment":2000}
expense = {"food": 0 , "travel": 0 , "clothes": 0 , "entertainment": 0}
while True:
    category = input("\nEnter category (food , travel , clothes , entertainment) or 'q' to exit: ").strip().lower()
    if category == 'q':
        break
    if category not in Budget:
        print("invalid category please try again")
        continue
    try:
        amount = float(input(f"enter amount spent on {category}:"))
    except ValueError:
        print("please enter a valid number")
        continue
    expense[category] += amount
    if expense[category] > Budget[category]:
        print(f"Warning : You have exceeded your budget for {category}.")
