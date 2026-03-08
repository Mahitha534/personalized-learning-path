from flask import Flask, render_template, request, redirect, session, jsonify
import sqlite3
from projects_data import projects

app = Flask(__name__)
app.secret_key = "secret123"

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ---------------- LEARNING PATHS ----------------
paths = {
    "C": [
        "C Programming Basics",
        "Control Statements",
        "Functions and Arrays",
        "Pointers",
        "Structures",
        "Mini Project",
        "Final Project"
    ],
    "Python": [
        "Python Basics",
        "Data Types",
        "Loops",
        "Functions",
        "OOP",
        "File Handling",
        "Final Project"
    ],
    "Java": [
        "Java Basics",
        "OOP Concepts",
        "Collections",
        "Exception Handling",
        "Multithreading",
        "Spring Boot",
        "Final Project"
    ],
    "JavaScript": [
        "JS Basics",
        "DOM Manipulation",
        "ES6",
        "Async JS",
        "React",
        "Node.js",
        "Final Project"
    ],
    "C++": [
        "C++ Basics",
        "Classes & Objects",
        "Inheritance",
        "Polymorphism",
        "STL",
        "Templates",
        "Final Project"
    ],
    "Data Structures": [
        "Arrays",
        "Linked List",
        "Stack",
        "Queue",
        "Trees",
        "Graphs",
        "Final Project"
    ]
}

# ---------------- LEARNING LINKS ----------------
learning_links = {

"C": {
    "Who developed C?": "https://www.youtube.com/watch?v=KJgsSFOSQv0",
    "Header for printf?": "https://www.youtube.com/watch?v=8PopR3x-VMY",
    "Loop executes at least once?": "https://www.youtube.com/watch?v=7Dh73z3icd8",
    "Array index starts from?": "https://www.youtube.com/watch?v=5_5oE5lgrhw",
    "C supports pointers?": "https://www.youtube.com/watch?v=zuegQmMdy8M",
    "Modulus operator?": "https://www.youtube.com/watch?v=0zYc5p1V0cE",
    "Input function?": "https://www.youtube.com/watch?v=FwpP_MsZWnU",
    "Single line comment?": "https://www.youtube.com/watch?v=1b0BCYbM2rQ",
    "Size of int?": "https://www.youtube.com/watch?v=7Dh73z3icd8",
    "C is?": "https://www.youtube.com/watch?v=irqbmMNs2Bo"
},

"Python": {
    "Who developed Python?": "https://www.youtube.com/watch?v=_uQrJ0TkZlc",
    "Function keyword?": "https://www.youtube.com/watch?v=9Os0o3wzS_I",
    "List uses?": "https://www.youtube.com/watch?v=ohCDWZgNIU0",
    "Comment symbol?": "https://www.youtube.com/watch?v=Y8Tko2YC5hA",
    "Python is?": "https://www.youtube.com/watch?v=rfscVS0vtbw",
    "File extension?": "https://www.youtube.com/watch?v=rfscVS0vtbw",
    "Input function?": "https://www.youtube.com/watch?v=0s20LhM4P8k",
    "Indentation for?": "https://www.youtube.com/watch?v=HGOBQPFzWKo",
    "Dynamic typed?": "https://www.youtube.com/watch?v=HGOBQPFzWKo",
    "Supports OOP?": "https://www.youtube.com/watch?v=JeznW_7DlB0"
},

"Java": {
    "Who developed Java?": "https://www.youtube.com/watch?v=eIrMbAQSU34",
    "Runs on?": "https://www.youtube.com/watch?v=Qgl81fPcLc8",
    "Starting method?": "https://www.youtube.com/watch?v=eIrMbAQSU34",
    "Inheritance keyword?": "https://www.youtube.com/watch?v=Zs342ePFvRI",
    "Object creation?": "https://www.youtube.com/watch?v=eIrMbAQSU34",
    "Extension?": "https://www.youtube.com/watch?v=eIrMbAQSU34",
    "Platform independent?": "https://www.youtube.com/watch?v=Qgl81fPcLc8",
    "Auto import?": "https://www.youtube.com/watch?v=eIrMbAQSU34",
    "Loop checks first?": "https://www.youtube.com/watch?v=Zs342ePFvRI",
    "Supports OOP?": "https://www.youtube.com/watch?v=Zs342ePFvRI"
},

"JavaScript": {
    "Runs in?": "https://www.youtube.com/watch?v=hdI2bqOjy3c",
    "Variable keyword?": "https://www.youtube.com/watch?v=W6NZfCO5SIk",
    "Console print?": "https://www.youtube.com/watch?v=W6NZfCO5SIk",
    "Extension?": "https://www.youtube.com/watch?v=hdI2bqOjy3c",
    "Developed by?": "https://www.youtube.com/watch?v=hdI2bqOjy3c",
    "Typed?": "https://www.youtube.com/watch?v=W6NZfCO5SIk",
    "Function keyword?": "https://www.youtube.com/watch?v=W6NZfCO5SIk",
    "DOM stands for?": "https://www.youtube.com/watch?v=0ik6X4DJKCc",
    "Used for?": "https://www.youtube.com/watch?v=hdI2bqOjy3c",
    "Comment symbol?": "https://www.youtube.com/watch?v=W6NZfCO5SIk"
},

"C++": {
    "Developer?": "https://www.youtube.com/watch?v=vLnPwxZdW4Y",
    "Extension of?": "https://www.youtube.com/watch?v=vLnPwxZdW4Y",
    "Class keyword?": "https://www.youtube.com/watch?v=ZzaPdXTrSb8",
    "OOP stands?": "https://www.youtube.com/watch?v=ZzaPdXTrSb8",
    "Scope operator?": "https://www.youtube.com/watch?v=ZzaPdXTrSb8",
    "Header for cout?": "https://www.youtube.com/watch?v=vLnPwxZdW4Y",
    "Constructor name?": "https://www.youtube.com/watch?v=ZzaPdXTrSb8",
    "Default access?": "https://www.youtube.com/watch?v=ZzaPdXTrSb8",
    "Code reuse?": "https://www.youtube.com/watch?v=ZzaPdXTrSb8",
    "Input operator?": "https://www.youtube.com/watch?v=vLnPwxZdW4Y"
},

"Data Structures": {
    "Stack follows?": "https://www.youtube.com/watch?v=wjI1WNcIntg",
    "Queue follows?": "https://www.youtube.com/watch?v=okr-XE8yTO8",
    "Binary tree children?": "https://www.youtube.com/watch?v=H5JubkIy_p8",
    "Binary search complexity?": "https://www.youtube.com/watch?v=P3YID7liBug",
    "Linked list uses?": "https://www.youtube.com/watch?v=N6dOwBde7-M",
    "Fastest average sort?": "https://www.youtube.com/watch?v=COk73cpQbFQ",
    "Graph has?": "https://www.youtube.com/watch?v=gXgEDyodOJU",
    "Heap is?": "https://www.youtube.com/watch?v=t0Cq6tVNRBA",
    "Array index?": "https://www.youtube.com/watch?v=QJNwK2uJyGs",
    "Stack operations?": "https://www.youtube.com/watch?v=wjI1WNcIntg"
}

}

# ---------------- QUESTIONS ----------------
questions = {
    "C": [
        {"q": "Who developed C?", "o": ["Dennis Ritchie", "James", "Guido", "Bjarne"], "a": "Dennis Ritchie"},
        {"q": "Header for printf?", "o": ["stdio.h", "math.h", "string.h"], "a": "stdio.h"},
        {"q": "Loop executes at least once?", "o": ["for", "while", "do-while"], "a": "do-while"},
        {"q": "Array index starts from?", "o": ["0", "1"], "a": "0"},
        {"q": "C supports pointers?", "o": ["Yes", "No"], "a": "Yes"},
        {"q": "Modulus operator?", "o": ["%", "/", "+"], "a": "%"},
        {"q": "Input function?", "o": ["scanf()", "input()"], "a": "scanf()"},
        {"q": "Single line comment?", "o": ["//", "#"], "a": "//"},
        {"q": "Size of int?", "o": ["4 bytes", "8 bytes"], "a": "4 bytes"},
        {"q": "C is?", "o": ["Middle-level", "Low-level"], "a": "Middle-level"},
    ],

    "Python": [
        {"q": "Who developed Python?", "o": ["Guido van Rossum", "Dennis"], "a": "Guido van Rossum"},
        {"q": "Function keyword?", "o": ["def", "function"], "a": "def"},
        {"q": "List uses?", "o": ["[]", "{}"], "a": "[]"},
        {"q": "Comment symbol?", "o": ["#", "//"], "a": "#"},
        {"q": "Python is?", "o": ["Interpreted", "Compiled"], "a": "Interpreted"},
        {"q": "File extension?", "o": [".py", ".java"], "a": ".py"},
        {"q": "Input function?", "o": ["input()", "scanf()"], "a": "input()"},
        {"q": "Indentation for?", "o": ["Block", "Decoration"], "a": "Block"},
        {"q": "Dynamic typed?", "o": ["Yes", "No"], "a": "Yes"},
        {"q": "Supports OOP?", "o": ["Yes", "No"], "a": "Yes"},
    ],
    "Java": [
        {"q": "Who developed Java?", "o": ["James Gosling", "Dennis"], "a": "James Gosling"},
        {"q": "Runs on?", "o": ["JVM", "CPU"], "a": "JVM"},
        {"q": "Starting method?", "o": ["main()", "start()"], "a": "main()"},
        {"q": "Inheritance keyword?", "o": ["extends", "inherit"], "a": "extends"},
        {"q": "Object creation?", "o": ["new", "create"], "a": "new"},
        {"q": "Extension?", "o": [".java", ".py"], "a": ".java"},
        {"q": "Platform independent?", "o": ["Yes", "No"], "a": "Yes"},
        {"q": "Auto import?", "o": ["java.lang", "java.util"], "a": "java.lang"},
        {"q": "Loop checks first?", "o": ["while", "do-while"], "a": "while"},
        {"q": "Supports OOP?", "o": ["Yes", "No"], "a": "Yes"},
    ],

    "JavaScript": [
        {"q": "Runs in?", "o": ["Browser", "JVM"], "a": "Browser"},
        {"q": "Variable keyword?", "o": ["var", "let", "const", "All"], "a": "All"},
        {"q": "Console print?", "o": ["console.log()", "print()"], "a": "console.log()"},
        {"q": "Extension?", "o": [".js", ".java"], "a": ".js"},
        {"q": "Developed by?", "o": ["Netscape", "Microsoft"], "a": "Netscape"},
        {"q": "Typed?", "o": ["Dynamically", "Statically"], "a": "Dynamically"},
        {"q": "Function keyword?", "o": ["function", "def"], "a": "function"},
        {"q": "DOM stands for?", "o": ["Document Object Model", "Data Object Model"], "a": "Document Object Model"},
        {"q": "Used for?", "o": ["Frontend", "Backend", "Both"], "a": "Both"},
        {"q": "Comment symbol?", "o": ["//", "#"], "a": "//"},
    ],

    "C++": [
        {"q": "Developer?", "o": ["Bjarne Stroustrup", "Dennis"], "a": "Bjarne Stroustrup"},
        {"q": "Extension of?", "o": ["C", "Java"], "a": "C"},
        {"q": "Class keyword?", "o": ["class", "struct"], "a": "class"},
        {"q": "OOP stands?", "o": ["Object Oriented Programming", "Other"], "a": "Object Oriented Programming"},
        {"q": "Scope operator?", "o": ["::", ":"], "a": "::"},
        {"q": "Header for cout?", "o": ["iostream", "stdio.h"], "a": "iostream"},
        {"q": "Constructor name?", "o": ["Same as class", "Different"], "a": "Same as class"},
        {"q": "Default access?", "o": ["private", "public"], "a": "private"},
        {"q": "Code reuse?", "o": ["Inheritance", "Loop"], "a": "Inheritance"},
        {"q": "Input operator?", "o": [">>", "<<"], "a": ">>"},
    ],

    "Data Structures": [
        {"q": "Stack follows?", "o": ["LIFO", "FIFO"], "a": "LIFO"},
        {"q": "Queue follows?", "o": ["FIFO", "LIFO"], "a": "FIFO"},
        {"q": "Binary tree children?", "o": ["2", "3"], "a": "2"},
        {"q": "Binary search complexity?", "o": ["O(log n)", "O(n)"], "a": "O(log n)"},
        {"q": "Linked list uses?", "o": ["Nodes", "Index"], "a": "Nodes"},
        {"q": "Fastest average sort?", "o": ["Quick", "Bubble"], "a": "Quick"},
        {"q": "Graph has?", "o": ["Nodes & Edges", "Only Nodes"], "a": "Nodes & Edges"},
        {"q": "Heap is?", "o": ["Tree", "Array"], "a": "Tree"},
        {"q": "Array index?", "o": ["0", "1"], "a": "0"},
        {"q": "Stack operations?", "o": ["Push & Pop", "Insert & Delete"], "a": "Push & Pop"},
    ]
}

# ---------------- ROUTES ----------------
@app.route("/")
def home():
    return render_template("home.html")

# REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO users (name,email,password) VALUES (?,?,?)",
                    (name, email, password))
        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email=? AND password=?",
                    (email, password))
        user = cur.fetchone()
        conn.close()

        if user:
            session["user_id"] = user[0]
            session["name"] = user[1]
            return redirect("/dashboard")

    return render_template("login.html")

# DASHBOARD
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect("/login")
    return render_template("dashboard.html", name=session["name"])

# GOAL
@app.route("/goal", methods=["GET", "POST"])
def goal():
    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":
        session["language"] = request.form["language"]
        session["topic_index"] = 0
        return redirect("/path")

    return render_template("goal.html")

# PATH
@app.route("/path")
def path():
    if "language" not in session:
        return redirect("/goal")

    language = session.get("language")
    selected_path = paths.get(language, [])

    return render_template("path.html", language=language, path=selected_path)

# TEST
@app.route("/test", methods=["GET", "POST"])
def test():

    if "language" not in session:
        return redirect("/goal")

    language = session.get("language")
    quiz = questions.get(language, [])

    if request.method == "POST":

        score = 0
        weak_topics = []

        for i, q in enumerate(quiz):

            selected = request.form.get(f"question{i}")

            if selected == q["a"]:
                score += 1
            else:
                weak_topics.append(q["q"])

        total = len(quiz)
        percentage = (score / total) * 100

        return render_template("result.html",
                               score=score,
                               total=total,
                               percentage=percentage,
                               language=language,
                               weak_topics=weak_topics,
                               learning_links=learning_links)

    return render_template("test.html", language=language, quiz=quiz)

# NEXT TOPIC
@app.route("/next_topic")
def next_topic():

    session["topic_index"] = session.get("topic_index", 0) + 1

    return redirect("/test")

# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")
# PROJECT RECOMMENDATIONS
@app.route("/recommend-projects")
def recommend_projects():

    if "language" not in session:
        return jsonify({"recommended_projects": []})

    language = session.get("language")

    recommended = []

    for p in projects:
        if language.lower() in [s.lower() for s in p["skills"]]:
            recommended.append(p)

    return jsonify({"recommended_projects": recommended})
if __name__ == "__main__":
    app.run(debug=True)