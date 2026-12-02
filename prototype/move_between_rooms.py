"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.
current_room = "Great Hall"

# TODO: Create the gameplay loop required by the milestone.
while  current_room != "exit":
# Within the loop, complete the required behavior in small steps:
     #   1. Display the current room.
     print(f"\nYou are in the {current_room}")
    
    #   2. Prompt for a movement command or "exit".
    command = input("Enter your move: ").strip().lower()

    #   3. Branch for a valid move, exit, or invalid input.
   if command == "exit"
      current_room = "exit"
      print("Thanks for playing! Goodbye.")
  elif command.startswith("go "):
      direction = command[3:].strip()
    #   4. Update the room only after a valid movement command.
    if direction in rooms[current_room]:
        current_room = rooms[current_room][direction]
    else:
        print("You can't go that way!")
else:
     print("Invalid input! Please enter "go [direction]" or "exit".")


#   5. Continue until the required exit condition is reached.

# TODO: Run and debug all milestone cases in prototype/README.md.
