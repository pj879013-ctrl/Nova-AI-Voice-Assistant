from word2number import w2n
import datetime
import math
import random
import re
import subprocess
import webbrowser
from web_search import search_web, format_search_results, get_spoken_answer
def convert_number_words(command):
    try:
        return w2n.word_to_num(command)
    except (ValueError, TypeError):
        return None

def normalize_spoken_numbers(command):
    words = command.lower().split()

    # Convert simple spoken number groups.
    number_words = {
        "zero", "one", "two", "three", "four", "five",
        "six", "seven", "eight", "nine", "ten",
        "eleven", "twelve", "thirteen", "fourteen",
        "fifteen", "sixteen", "seventeen", "eighteen",
        "nineteen", "twenty", "thirty", "forty",
        "fifty", "sixty", "seventy", "eighty", "ninety",
        "hundred", "thousand", "point"
    }

    result = []
    i = 0

    while i < len(words):
        if words[i] in number_words:
            group = []
            while i < len(words) and (
                words[i] in number_words or words[i] == "and"
            ):
                group.append(words[i])
                i += 1

            try:
                result.append(str(w2n.word_to_num(" ".join(group))))
            except ValueError:
                result.extend(group)
        else:
            result.append(words[i])
            i += 1

    return " ".join(result)
# ==========================================
# NOVA COMMAND ENGINE - 50 COMMANDS
# ==========================================

last_response = ""
 # ------------------------------------------
# 6. GENERAL KNOWLEDGE MODULE
# ------------------------------------------

quiz_state = {
    "active": False,
    "question_index": 0,
    "score": 0
}

GK_QUESTIONS = [
    {
        "question": "What is the capital of India?",
        "answer": "New Delhi",
        "accepted": ["new delhi", "delhi"]
    },
    {
        "question": "Which is the largest planet in our solar system?",
        "answer": "Jupiter",
        "accepted": ["jupiter"]
    },
    {
        "question": "Which is the largest ocean in the world?",
        "answer": "Pacific Ocean",
        "accepted": ["pacific", "pacific ocean"]
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "answer": "Mars",
        "accepted": ["mars"]
    },
    {
        "question": "Who wrote the Indian national anthem?",
        "answer": "Rabindranath Tagore",
        "accepted": ["rabindranath tagore", "tagore"]
    }
]



def gk_command(command):

    global quiz_state

    command = command.lower().strip()
    command = re.sub(r"[^\w\s]", "", command)
    command = re.sub(r"\s+", " ", command)

    # Stop the quiz
    if quiz_state["active"] and any(
        phrase in command
        for phrase in ["stop quiz", "exit quiz", "cancel quiz"]
    ):
        quiz_state = {
            "active": False,
            "question_index": 0,
            "score": 0
        }
        return "Your quiz has been stopped."

    # Start a new quiz
    if any(
        phrase in command
        for phrase in [
            "start general knowledge quiz",
            "start gk quiz",
            "start quiz",
            "begin general knowledge quiz"
        ]
    ):
        if not GK_QUESTIONS:
            return "Sorry, no quiz questions are available."

        quiz_state = {
            "active": True,
            "question_index": 0,
            "score": 0
        }

        return (
            "Welcome to Nova's General Knowledge Quiz! "
            f"There are {len(GK_QUESTIONS)} questions. Let's begin. "
            + GK_QUESTIONS[0]["question"]
        )

    # Process answers during an active quiz
    if quiz_state["active"]:

        index = quiz_state["question_index"]

        if index >= len(GK_QUESTIONS):
            quiz_state = {
                "active": False,
                "question_index": 0,
                "score": 0
            }
            return "The quiz has already been completed."

        current_question = GK_QUESTIONS[index]

        user_answer = command.strip()

        accepted_answers = [
            re.sub(r"[^\w\s]", "", answer.lower()).strip()
            for answer in current_question["accepted"]
        ]

        if user_answer in accepted_answers:
            quiz_state["score"] += 1
            result = "Correct! "
        else:
            result = (
                f"Not quite. The correct answer is "
                f"{current_question['answer']}. "
            )

        quiz_state["question_index"] += 1

        # Finish the quiz
        if quiz_state["question_index"] >= len(GK_QUESTIONS):

            score = quiz_state["score"]
            total = len(GK_QUESTIONS)

            quiz_state = {
                "active": False,
                "question_index": 0,
                "score": 0
            }

            return (
                result
                + f"Quiz completed! Your score is {score} "
                f"out of {total}."
            )

        # Ask the next question
        next_question = GK_QUESTIONS[
            quiz_state["question_index"]
        ]["question"]

        return result + "Next question. " + next_question

    # Direct General Knowledge answers
    knowledge = {

        # India
        "capital of india": "The capital of India is New Delhi.",
        "prime minister of india": "The Prime Minister of India is Narendra Modi.",
        "president of india": "The President of India is Droupadi Murmu.",
        "capital of maharashtra": "The capital of Maharashtra is Mumbai.",
        "chief minister of maharashtra": "The Chief Minister of Maharashtra is Devendra Fadnavis.",
        "national animal of india": "The national animal of India is the Bengal tiger.",
        "national bird of india": "The national bird of India is the Indian peacock.",
        "national flower of india": "The national flower of India is the lotus.",
        "national anthem of india": "The national anthem of India is Jana Gana Mana.",
        "currency of india": "The currency of India is the Indian rupee.",

        # World
        "capital of australia": "The capital of Australia is Canberra.",
        "capital of japan": "The capital of Japan is Tokyo.",
        "president of america": "The President of the United States is Donald Trump.",
        "president of usa": "The President of the United States is Donald Trump.",
        "capital of usa": "The capital of the United States is Washington, D.C.",
        "currency of japan": "The currency of Japan is the Japanese yen.",

        # Science
        "largest planet": "Jupiter is the largest planet in our solar system.",
        "red planet": "Mars is known as the Red Planet.",
        "largest ocean": "The Pacific Ocean is the largest ocean in the world.",
        "smallest continent": "Australia is the smallest continent.",
        "who discovered penicillin": "Alexander Fleming discovered penicillin in 1928.",
        "who invented the telephone": "Alexander Graham Bell is widely credited with inventing the telephone.",
        "how many continents": "There are seven continents.",
        "how many oceans": "There are five commonly recognized oceans.",
        "father of computers": "Charles Babbage is widely known as the father of the computer.",

        # Famous personalities
        "who is virat kohli": "Virat Kohli is an Indian international cricketer and former captain of the Indian cricket team.",
        "virat kohli": "Virat Kohli is a well-known Indian international cricketer.",
        "who is mahatma gandhi": "Mahatma Gandhi was a leader of India's independence movement.",
        "who wrote jana gana mana": "Rabindranath Tagore wrote Jana Gana Mana."
    }

    # Match known questions
    for keyword, answer in knowledge.items():
        if keyword in command:
            return answer

    return None

# ------------------------------------------
# 1. TIME AND CALENDAR COMMANDS (1-10)
# ------------------------------------------

def calendar_command(command):

    now = datetime.datetime.now()
    today = now.date()

    if "tomorrow" in command:
        tomorrow = today + datetime.timedelta(days=1)
        return f"Tomorrow's date is {tomorrow.strftime('%d %B %Y')}."

    if "yesterday" in command:
        yesterday = today - datetime.timedelta(days=1)
        return f"Yesterday's date was {yesterday.strftime('%d %B %Y')}."

    if "how many days" in command and "month" in command:
        days_left = (
            datetime.date(today.year, today.month,
                          calendar_month_days(today.year, today.month))
            - today
        ).days
        return f"There are {days_left} days remaining in this month."

    if "time and date" in command or "date and time" in command:
        return now.strftime("It is %I:%M %p on %d %B %Y.")

    if "time" in command:
        return f"The current time is {now.strftime('%I:%M %p')}."

    if "date" in command:
        return f"Today's date is {now.strftime('%d %B %Y')}."

    if "day" in command or "weekday" in command:
        return f"Today is {now.strftime('%A')}."

    if "month" in command:
        return f"The current month is {now.strftime('%B')}."

    if "year" in command:
        return f"The current year is {now.year}."

    return None


def calendar_month_days(year, month):
    import calendar
    return calendar.monthrange(year, month)[1]


# ------------------------------------------
# 2. CONVERSATION COMMANDS (11-20)
# ------------------------------------------

def conversation_command(command):

    if "hello" in command or "hi" in command:
        return "Hello! How can I help you today?"

    if "how are you" in command:
        return "I am doing great! Thank you for asking."

    if "your name" in command:
        return "My name is Nova, your personal AI assistant."

    if "who created you" in command or "who made you" in command:
        return "I was created as a Python AI assistant project."

    if "what can you do" in command or "capabilities" in command:
        return (
            "I can answer date and time questions, perform calculations, "
            "open applications, and provide basic information."
        )

    if "joke" in command:
        jokes = [
            "Why did the computer go to the doctor? Because it had a virus!",
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "What is a computer's favourite snack? Microchips!"
        ]
        return random.choice(jokes)

    if "motivate" in command or "motivation" in command:
        messages = [
            "Believe in yourself. Every small step takes you closer to success.",
            "Keep learning, keep building, and never stop improving.",
            "Your progress matters more than perfection. Keep going!"
        ]
        return random.choice(messages)

    if "thank" in command:
        return "You're welcome! Happy to help."

    if "intelligent" in command:
        return "I am designed to assist you with useful tasks and information."

    if "goodbye" in command or "bye" in command:
        return "Goodbye! Have a wonderful day."

    return None


# ------------------------------------------
# 3. CALCULATOR AND UTILITIES (21-30)
# ------------------------------------------

def calculator_command(command):

    # Percentage
    match = re.search(
        r"(\d+(?:\.\d+)?)\s*(?:percent|%)\s*(?:of)\s*(\d+(?:\.\d+)?)",
        command
    )

    if match:
        percentage = float(match.group(1))
        number = float(match.group(2))
        result = percentage * number / 100
        return f"{percentage:g} percent of {number:g} is {result:g}."

    # Square root
    match = re.search(
        r"(?:square root of|sqrt)\s*(\d+(?:\.\d+)?)",
        command
    )

    if match:
        number = float(match.group(1))

        result = math.sqrt(number)

        return f"The square root of {number:g} is {result:g}."

    # Square
    match = re.search(
        r"(?:square of)\s*(\d+(?:\.\d+)?)",
        command
    )

    if match:
        number = float(match.group(1))
        return f"The square of {number:g} is {number ** 2:g}."

    # Count from 1 to 10
    if "count" in command and "10" in command:
        return "Here are the numbers: " + ", ".join(str(i) for i in range(1, 11))

    # Unit conversions
    match = re.search(
        r"(\d+(?:\.\d+)?)\s*kilometres?\s*(?:to|into)\s*metres?",
        command
    )

    if match:
        value = float(match.group(1))
        return f"{value:g} kilometres is {value * 1000:g} metres."

    match = re.search(
        r"(\d+(?:\.\d+)?)\s*metres?\s*(?:to|into)\s*kilometres?",
        command
    )

    if match:
        value = float(match.group(1))
        return f"{value:g} metres is {value / 1000:g} kilometres."

   
    
# Basic arithmetic - words and mathematical symbols
    patterns = [
        (r"(\d+(?:\.\d+)?)\s*(?:\+|plus|added to)\s*(\d+(?:\.\d+)?)", "+"),
        (r"(\d+(?:\.\d+)?)\s*(?:-|minus|subtract)\s*(\d+(?:\.\d+)?)", "-"),
        (r"(\d+(?:\.\d+)?)\s*(?:\*|x|times|multiplied by|into)\s*(\d+(?:\.\d+)?)", "*"),
        (r"(\d+(?:\.\d+)?)\s*(?:/|divided by|divide by)\s*(\d+(?:\.\d+)?)", "/")
    ]



    for pattern, operator in patterns:

        match = re.search(pattern, command)

        if match:
            a = float(match.group(1))
            b = float(match.group(2))

            if operator == "+":
                result = a + b
            elif operator == "-":
                result = a - b
            elif operator == "*":
                result = a * b
            else:
                if b == 0:
                    return "Division by zero is not allowed."
                result = a / b

            return f"The answer is {result:g}."

    return None


# ------------------------------------------
# 4. WINDOWS AND WEBSITE COMMANDS (31-40)
# ------------------------------------------

def desktop_command(command):

    applications = {
        "notepad": ["notepad.exe"],
        "calculator": ["calc.exe"],
        "paint": ["mspaint.exe"],
        "file explorer": ["explorer.exe"],
        "task manager": ["taskmgr.exe"],
        "settings": ["cmd", "/c", "start", "", "ms-settings:"],
        "command prompt": ["cmd.exe"]
    }

    websites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "gmail": "https://mail.google.com"
    }

    # Check websites
    for name, url in websites.items():

        if f"open {name}" in command:
            webbrowser.open(url)
            return f"Opening {name.title()} in your browser."

    # Check desktop applications
    for name, application in applications.items():

        if f"open {name}" in command:

            try:
                subprocess.Popen(application)
                return f"Opening {name.title()}."

            except FileNotFoundError:
                return f"Sorry, I could not find {name.title()} on this computer."

            except Exception:
                return f"I could not open {name.title()}."

    return None


# ------------------------------------------
# 5. INFORMATION AND CONTROL (41-50)
# ------------------------------------------

def information_command(command):

    global last_response

    if "artificial intelligence" in command:
        return (
            "Artificial intelligence is a field of computer science "
            "that develops systems capable of performing tasks "
            "that normally require human intelligence."
        )

    if "machine learning" in command:
        return (
            "Machine learning is a branch of artificial intelligence "
            "that allows computers to learn patterns from data."
        )

    if "python" in command:
        return (
            "Python is a popular programming language used in "
            "artificial intelligence, machine learning, automation and web development."
        )

    if "bioinformatics" in command:
        return (
            "Bioinformatics combines biology, computer science and "
            "data analysis to study biological information."
        )

    if "study tip" in command:
        return (
            "Study in focused sessions, practise regularly, "
            "and revise what you have learned."
        )

    if "programming tip" in command:
        return (
            "Practise coding every day, understand errors, "
            "and build small projects to improve your programming skills."
        )

    if "repeat" in command and "response" in command:
        return last_response or "There is no previous response to repeat."

    if "clear conversation history" in command:
        return "Please use the Clear Activity History button on the dashboard."

    if "commands" in command or "support" in command:
        return (
            "I support fifty planned commands across calendar, "
            "conversation, calculator, desktop applications and information."
        )

    return None
# ------------------------------------------
# 7. ONLINE WEB SEARCH
# ------------------------------------------

# ------------------------------------------
# 7. ONLINE WEB SEARCH
# ------------------------------------------



def online_search_command(command):
    print("Nova is searching the internet...")

    results = search_web(command, max_results=5)

    if not results:
        return "Sorry, I couldn't find online information. Please try again."

    return get_spoken_answer(results)

# ------------------------------------------
# MAIN COMMAND ROUTER
# ------------------------------------------

def process_command(command):

    global last_response

    command = normalize_spoken_numbers(command).strip()

    if not command:
        return "I did not receive a command."

    # 1. General Knowledge and Quiz
    response = gk_command(command)

    # 2. Calendar
    if response is None:
        response = calendar_command(command)

    # 3. Calculator
    if response is None:
        response = calculator_command(command)

    # 4. Desktop applications
    if response is None:
        response = desktop_command(command)

    # 5. Information
    if response is None:
        response = information_command(command)

    # 6. Conversation
    if response is None:
        response = conversation_command(command)

    # 7. Internet search
    if response is None:
        response = online_search_command(command)

    # 8. Fallback response
    if response is None:
        response = (
            "Sorry, I don't understand that command yet. "
            "Please try another command."
        )

    last_response = response

    return response