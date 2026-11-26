from command_engine import process_command

tests = [
    "twenty plus twenty five",
    "fifty minus fifteen",
    "twelve multiplied by five",
    "one hundred divided by five",
    "what is twenty plus twenty five"
]

for command in tests:
    print("\nYou:", command)
    print("Nova:", process_command(command))