"""
Create a simple application that simulates a dungeon crawler game. 
The user navigates through a 2D grid representing a dungeon, 
with the goal of finding a specific item and then exiting the dungeon.

Dynamic 2D grid (type in for columns and rows)
Start position, specific item, exiting position dynamic
Dungeon is fully open (no walls or obstacles)
Prompt the user to find the specific item if exit the dungeon first
User can specify the movement direction (move 1 unit)

Class Dungeon:
- Constructor to initialize the grid: 
+ enter the number of rows and columns + status (item found or not)
+ position of the specific item and exiting position

Class Player:
- Constructor to initialize the player position (current position): start position
- Function to move the player in the grid (up, down, left, right): Update the player current position
+ If move => still in the dungeon boundaries => a warning 
+ If move to the exit: if without the item => prompt the player to find the item first)

"""

class Dungeon:
    def __init__(self, rows, cols, item_pos_x, item_pos_y, exit_pos_x, exit_pos_y):
        self.rows = rows
        self.cols = cols
        self.item_pos_x = item_pos_x
        self.item_pos_y = item_pos_y
        self.exit_pos_x = exit_pos_x
        self.exit_pos_y = exit_pos_y
        self.found = False
    def check_status(self):
        return self.found
    def update_status(self):
        self.found = True
        
class Player:
    def __init__(self, start_x, start_y):
        self.current_x = start_x
        self.current_y = start_y
    def move(self, direction, dungeon: Dungeon):
        if direction == "L":
            if self.current_x - 1 < 1:
                return "Going out of bound"
            elif self.current_x - 1 == dungeon.item_pos_x and self.current_y == dungeon.item_pos_y:
                dungeon.update_status()
                self.current_x -= 1
                return "Pick up the item"

            elif self.current_x - 1 == dungeon.exit_pos_x and self.current_y == dungeon.exit_pos_y:
                if dungeon.check_status() == True:
                    return "You win"
                else:
                    return "Please find the item first"
            else:
                self.current_x -= 1
                return f"Current position ({self.current_x}, {self.current_y})"

        elif direction == "R":
            if self.current_x + 1 > dungeon.cols:
                return "Going out of bound"
            elif self.current_x + 1 == dungeon.item_pos_x and self.current_y == dungeon.item_pos_y:
                dungeon.update_status()
                self.current_x += 1
                return "Pick up the item"

            elif self.current_x + 1 == dungeon.exit_pos_x and self.current_y == dungeon.exit_pos_y:
                if dungeon.check_status() == True:
                    return "You win"
                else:
                    return "Please find the item first"
            else:
                self.current_x += 1
                return f"Current position ({self.current_x}, {self.current_y})"
                
        elif direction == "U":
            if self.current_y - 1 < 1:
                return "Going out of bound"
            elif self.current_x == dungeon.item_pos_x and self.current_y - 1 == dungeon.item_pos_y:
                dungeon.update_status()
                self.current_y -= 1
                return "Pick up the item"

            elif self.current_x == dungeon.exit_pos_x and self.current_y - 1 == dungeon.exit_pos_y:
                if dungeon.check_status() == True:
                    return "You win"
                else:
                    return "Please find the item first"
            else:
                self.current_y -= 1
                return f"Current position ({self.current_x}, {self.current_y})"

        elif direction == "D":
            if self.current_y + 1 > dungeon.rows:
                return "Going out of bound"
            elif self.current_x == dungeon.item_pos_x and self.current_y + 1 == dungeon.item_pos_y:
                dungeon.update_status()
                self.current_y += 1
                return "Pick up the item"
            elif self.current_x == dungeon.exit_pos_x and self.current_y + 1 == dungeon.exit_pos_y:
                if dungeon.check_status() == True:
                    return "You win"
                else:
                    return "Please find the item first"
            else:
                self.current_y += 1
                return f"Current position ({self.current_x}, {self.current_y})"

        else:
            return "Please enter a valid direction"
        
        
       
# Test Case for Dungeon Crawler

# Create dungeon: 5x5 grid, item at (2,2), exit at (5,5)
dungeon = Dungeon(5, 5, 2, 2, 5, 5)

# Create player starting at (1,1)
player = Player(1, 1)

# Try to move left (out of bounds)
print(player.move("L", dungeon))  # Expect "Going out of bound"

# Move right toward item
print(player.move("R", dungeon))  # (2,1)
print(player.move("D", dungeon))  # (2,2) → should find item

# Try to exit without item (simulate starting fresh)
dungeon2 = Dungeon(5, 5, 2, 2, 5, 5)
player2 = Player(4, 5)
print(player2.move("R", dungeon2))  # Expect "Please find the item first"

# Move player1 (with item) to exit
print(player.move("D", dungeon))  # (2,3)
print(player.move("D", dungeon))  # (2,4)
print(player.move("D", dungeon))  # (2,5)
print(player.move("R", dungeon))  # (3,5)
print(player.move("R", dungeon))  # (4,5)
print(player.move("R", dungeon))  # (5,5) → should win




####################################################################3
# Cleaner design
class Dungeon:
    def __init__(self, rows, cols, item_pos, exit_pos):
        self.rows = rows
        self.cols = cols
        self.item_pos = item_pos
        self.exit_pos = exit_pos
        self.found = False

    def is_within_bounds(self, x, y):
        return 1 <= x <= self.cols and 1 <= y <= self.rows

    def is_item(self, x, y):
        return (x, y) == self.item_pos and not self.found

    def is_exit(self, x, y):
        return (x, y) == self.exit_pos

    def pick_item(self):
        self.found = True


class Player:
    DIRECTIONS = {"L": (-1, 0), "R": (1, 0), "U": (0, -1), "D": (0, 1)}

    def __init__(self, start_x, start_y):
        self.x = start_x
        self.y = start_y
        self.has_item = False

    def move(self, direction, dungeon: Dungeon):
        if direction not in self.DIRECTIONS:
            return "Please enter a valid direction"

        dx, dy = self.DIRECTIONS[direction]
        new_x, new_y = self.x + dx, self.y + dy

        if not dungeon.is_within_bounds(new_x, new_y):
            return "Going out of bound"

        # Update position
        self.x, self.y = new_x, new_y

        # Check what happens at the new position
        return self.check_position(dungeon)

    def check_position(self, dungeon: Dungeon):
        if dungeon.is_item(self.x, self.y):
            dungeon.pick_item()
            self.has_item = True
            return "🎉 Picked up the item!"

        if dungeon.is_exit(self.x, self.y):
            if self.has_item:
                return "🏆 You win! Exited with the item."
            else:
                return "⚠️ Found exit, but you need the item first."

        return f"Current position ({self.x}, {self.y})"

# -----------------------
# Example usage / test
# -----------------------
dungeon = Dungeon(5, 5, item_pos=(2, 2), exit_pos=(5, 5))
player = Player(1, 1)

# Moves
print(player.move("L", dungeon))  # Out of bounds
print(player.move("R", dungeon))  # (2,1)
print(player.move("D", dungeon))  # (2,2) → picks up item
print(player.move("D", dungeon))  # (2,3)
print(player.move("D", dungeon))  # (2,4)
print(player.move("D", dungeon))  # (2,5)
print(player.move("R", dungeon))  # (3,5)
print(player.move("R", dungeon))  # (4,5)
print(player.move("R", dungeon))  # (5,5) → wins