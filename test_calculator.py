
from command_engine import process_command

tests = [
    "20 + 25",
    "calculate 50 - 15",
    "calculate 12 * 5",
    "calculate 100 / 5",
    "calculate 25 plus 30",
    "calculate 100 divided by 5"
    "What is 20 plus 25?",
    "Calculate 15 percent of 200"
]

for command in tests:
    print("\nYou:", command)
    print("Nova:", process_command(command))
