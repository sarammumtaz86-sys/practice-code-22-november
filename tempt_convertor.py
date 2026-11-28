while True:
  print("\n--- Temperature Converter ---")
  print("1. Celsius to Fahrenheit")
  print("2. Fahrenheit to Celsius")
  print("3. Exit")

  choice = input("Choose an option (1-3): ")

  while True:
  print("\n--- Temperature Converter ---")
  print("1. Celsius to Fahrenheit")
  print("2. Fahrenheit to Celsius")
  print("3. Exit")

  choice = input("Choose an option (1-3): ")

  if choice == "1":
    try:
      c = float(input("Enter temperature in Celsius: "))
      f = (c * 9 / 5) + 32
      print(f"Result: {c}°C = {f:.2f}°F")
    except ValueError:
      print("Invalid input. Please enter a number.")

  elif choice == "2":
    try:
      f = float(input("Enter temperature in Fahrenheit: "))
      c = (f - 32) * 5 / 9
      print(f"Result: {f}°F = {c:.2f}°C")
    except ValueError:
      print("Invalid input. Please enter a number.")

  elif choice == "3":
    print("Goodbye!")
    break

  else:
    print("Please choose 1, 2, or 3.")while True:
 