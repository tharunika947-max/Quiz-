from flask import Flask, render_template, request, session, redirect, url_for
import json
import os
import random

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = "quiz_secret_key_2024"

# Extended question bank - questions will be randomly selected each session
QUESTION_BANK = [
    {
        "id": 1,
        "question": "What data type is created by this code: x = (1, 2, 3)?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": "Tuple",
        "category": "Data Types"
    },
    {
        "id": 2,
        "question": "Which keyword is used to create a function in Python?",
        "options": ["function", "func", "def", "define"],
        "answer": "def",
        "category": "Functions"
    },
    {
        "id": 3,
        "question": "What will be the output of: print(2 ** 3)?",
        "options": ["6", "8", "5", "9"],
        "answer": "8",
        "category": "Operators"
    },
    {
        "id": 4,
        "question": "Which method removes an item from a list?",
        "options": ["delete()", "remove()", "pop()", "Both remove() and pop()"],
        "answer": "Both remove() and pop()",
        "category": "Lists"
    },
    {
        "id": 5,
        "question": "What is the correct way to create a dictionary in Python?",
        "options": ["d = {}", "d = []", "d = ()", "d = set()"],
        "answer": "d = {}",
        "category": "Dictionaries"
    },
    {
        "id": 6,
        "question": "Which built-in function returns the length of an object?",
        "options": ["length()", "size()", "len()", "count()"],
        "answer": "len()",
        "category": "Built-in Functions"
    },
    {
        "id": 7,
        "question": "What does the 'in' keyword do in Python?",
        "options": ["Declares a variable", "Checks membership", "Iterates a loop", "Imports modules"],
        "answer": "Checks membership",
        "category": "Keywords"
    },
    {
        "id": 8,
        "question": "How do you write a comment in Python?",
        "options": ["// comment", "/* comment */", "# comment", "-- comment"],
        "answer": "# comment",
        "category": "Syntax"
    },
    {
        "id": 9,
        "question": "What will be the output of: list(range(3))?",
        "options": ["[0, 1, 2]", "[1, 2, 3]", "[0, 1]", "[1, 2]"],
        "answer": "[0, 1, 2]",
        "category": "Built-in Functions"
    },
    {
        "id": 10,
        "question": "Which of the following is an immutable data type?",
        "options": ["List", "Dictionary", "Tuple", "Set"],
        "answer": "Tuple",
        "category": "Data Types"
    },
    {
        "id": 11,
        "question": "What is the output of: print(type([]))?",
        "options": ["<class 'list'>", "<class 'array'>", "<class 'tuple'>", "list"],
        "answer": "<class 'list'>",
        "category": "Data Types"
    },
    {
        "id": 12,
        "question": "How do you access the last element of a list 'items'?",
        "options": ["items[0]", "items[-1]", "items[len(items)]", "items.last()"],
        "answer": "items[-1]",
        "category": "Lists"
    },
    {
        "id": 13,
        "question": "What keyword is used to handle exceptions in Python?",
        "options": ["catch", "except", "handle", "error"],
        "answer": "except",
        "category": "Exception Handling"
    },
    {
        "id": 14,
        "question": "Which method converts a string to lowercase?",
        "options": ["lower()", "toLower()", "lowercase()", "downcase()"],
        "answer": "lower()",
        "category": "String Methods"
    },
    {
        "id": 15,
        "question": "What does the 'pass' statement do in Python?",
        "options": ["Skips to next loop", "Passes control to next function", "Does nothing/placeholder", "Exits program"],
        "answer": "Does nothing/placeholder",
        "category": "Keywords"
    },
    {
        "id": 16,
        "question": "How do you create an empty list in Python?",
        "options": ["[]", "{}", "()", "list()"],
        "answer": "[]",
        "category": "Lists"
    },
    {
        "id": 17,
        "question": "What is the correct way to import a module 'math'?",
        "options": ["from math", "import math", "include math", "use math"],
        "answer": "import math",
        "category": "Modules"
    },
    {
        "id": 18,
        "question": "Which operator checks if two values are equal?",
        "options": ["=", "==", "!=", "==="],
        "answer": "==",
        "category": "Operators"
    },
    {
        "id": 19,
        "question": "What will 'None' return in a function if no return statement is given?",
        "options": ["Error", "0", "None", "False"],
        "answer": "None",
        "category": "Functions"
    },
    {
        "id": 20,
        "question": "How do you check if a key exists in a dictionary?",
        "options": ["key in dict", "dict.has(key)", "dict.contains(key)", "dict[key]"],
        "answer": "key in dict",
        "category": "Dictionaries"
    },
    {
        "id": 21,
        "question": "What is the output of: print('Hello' * 3)?",
        "options": ["HelloHelloHello", "3Hello", "Hello3", "Error"],
        "answer": "HelloHelloHello",
        "category": "String Operations"
    },
    {
        "id": 22,
        "question": "Which loop is used to iterate through items in a list?",
        "options": ["while loop", "for loop", "do-while loop", "repeat loop"],
        "answer": "for loop",
        "category": "Loops"
    },
    {
        "id": 23,
        "question": "What does the split() method do?",
        "options": ["Joins strings", "Splits string into list", "Removes characters", "Replaces characters"],
        "answer": "Splits string into list",
        "category": "String Methods"
    },
    {
        "id": 24,
        "question": "How do you add an element to the end of a list?",
        "options": ["add()", "append()", "insert()", "extend()"],
        "answer": "append()",
        "category": "Lists"
    },
    {
        "id": 25,
        "question": "What is a lambda function?",
        "options": ["Named function", "Anonymous function", "Built-in function", "Class function"],
        "answer": "Anonymous function",
        "category": "Functions"
    },
    {
        "id": 26,
        "question": "Which method removes whitespace from both ends of a string?",
        "options": ["strip()", "trim()", "clean()", "remove()"],
        "answer": "strip()",
        "category": "String Methods"
    },
    {
        "id": 27,
        "question": "What will be the output of: bool(0)?",
        "options": ["True", "False", "None", "0"],
        "answer": "False",
        "category": "Type Conversion"
    },
    {
        "id": 28,
        "question": "How do you iterate through key-value pairs in a dictionary?",
        "options": ["for item in dict", "for key, value in dict.items()", "for key in dict.keys()", "for dict.items()"],
        "answer": "for key, value in dict.items()",
        "category": "Dictionaries"
    },
    {
        "id": 29,
        "question": "What is the output of: 5 / 2 in Python 3?",
        "options": ["2", "2.5", "2.0", "Error"],
        "answer": "2.5",
        "category": "Operators"
    },
    {
        "id": 30,
        "question": "Which method adds multiple items to a list?",
        "options": ["add()", "insert()", "extend()", "append()"],
        "answer": "extend()",
        "category": "Lists"
    },
]

def get_random_questions(count=10):
    """Select random questions from the question bank"""
    return random.sample(QUESTION_BANK, min(count, len(QUESTION_BANK)))


@app.route("/")
def index():
    session.clear()
    return render_template("index.html")


@app.route("/start", methods=["POST"])
def start():
    name = request.form.get("name", "").strip()
    if not name:
        return redirect(url_for("index"))
    
    # Get random questions for this session
    random_questions = get_random_questions(10)
    
    session["name"] = name
    session["current"] = 0
    session["score"] = 0
    session["answers"] = []
    session["questions"] = random_questions
    
    return redirect(url_for("quiz"))


@app.route("/quiz")
def quiz():
    if "name" not in session:
        return redirect(url_for("index"))
    
    questions = session.get("questions", [])
    if not questions:
        return redirect(url_for("index"))
    
    idx = session.get("current", 0)
    if idx >= len(questions):
        return redirect(url_for("result"))
    
    question = questions[idx]
    total = len(questions)
    return render_template("quiz.html", question=question, idx=idx, total=total,
                           name=session["name"], score=session["score"])


@app.route("/answer", methods=["POST"])
def answer():
    if "name" not in session:
        return redirect(url_for("index"))
    
    questions = session.get("questions", [])
    if not questions:
        return redirect(url_for("index"))
    
    idx = session.get("current", 0)
    if idx >= len(questions):
        return redirect(url_for("result"))

    selected = request.form.get("option")
    correct = questions[idx]["answer"]
    is_correct = selected == correct

    answers = session.get("answers", [])
    answers.append({
        "question": questions[idx]["question"],
        "selected": selected,
        "correct": correct,
        "is_correct": is_correct,
        "category": questions[idx]["category"]
    })
    session["answers"] = answers

    if is_correct:
        session["score"] = session.get("score", 0) + 1

    session["current"] = idx + 1
    return redirect(url_for("quiz"))


@app.route("/result")
def result():
    if "name" not in session:
        return redirect(url_for("index"))
    
    questions = session.get("questions", [])
    score = session.get("score", 0)
    total = len(questions) if questions else 10
    name = session.get("name", "")
    answers = session.get("answers", [])
    percent = round((score / total) * 100) if total > 0 else 0

    if percent >= 90:
        grade = "Outstanding! 🌟"
    elif percent >= 80:
        grade = "Excellent! 🏆"
    elif percent >= 70:
        grade = "Great Job! 👍"
    elif percent >= 60:
        grade = "Good Effort! 💪"
    elif percent >= 50:
        grade = "Keep Practicing! 📚"
    else:
        grade = "Try Again! 🚀"

    return render_template("result.html", score=score, total=total,
                           name=name, answers=answers, percent=percent, grade=grade)


if __name__ == "__main__":
    app.run(debug=True)