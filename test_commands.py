
from command_engine import process_command

print("================================")
print("       NOVA COMMAND TEST")
print("================================")

test_commands = [
    "what time is it",
    "what day is today",
    "what is tomorrow's date",
    "hello nova",
    "tell me a joke",
    "calculate 25 plus 30",
    "calculate 100 divided by 5",
    "what is 15 percent of 200",
    "find the square of 8",
    "open notepad",
    "what is machine learning",
    "give me a study tip"
]

for command in test_commands:

    print("\nYou:", command)

    response = process_command(command)

    print("Nova:", response)
