def play_game():
  print("Welcome to the Number Guessing Game!")
  random_number=generate_random_number()
  attempts = 0
  while True:
    guess = get_user_guess()
    attempts += 1

    if guess < random_number:
      print("Too low!")
    elif guess > random_number:
      print("Too high!")
    else:
      print(f"Congratulations! You've guessed the number {random_number} in {attempts} attempts.")
      break