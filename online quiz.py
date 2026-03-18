import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt

# ---------------- DATABASE ----------------
conn = sqlite3.connect("quiz_users.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS users(
    username TEXT PRIMARY KEY,
    password TEXT
)""")

cur.execute("""CREATE TABLE IF NOT EXISTS results(
    username TEXT,
    score INTEGER,
    date TEXT
)""")

conn.commit()


# ---------------- QUESTION CLASS ----------------
class Question:
    def __init__(self, text, options, correct_answer, category, difficulty):
        self.text = text
        self.options = options
        self.correct_answer = correct_answer
        self.category = category
        self.difficulty = difficulty


# ---------------- QUIZ SYSTEM ----------------
class QuizSystem:
    def __init__(self, username):
        self.username = username
        self.questions = []
        self.user_answers = []

    def load_questions(self):
        self.questions = [
            Question("What is the chemical symbol for Gold?",
                     {"A": "Ag", "B": "Au", "C": "Fe", "D": "Gd"}, "B", "Science", "Easy"),
            Question("Which planet is known as the Red Planet?",
                     {"A": "Venus", "B": "Mars", "C": "Jupiter", "D": "Saturn"}, "B", "Science", "Easy"),
            Question("What is the hardest natural substance on Earth?",
                     {"A": "Gold", "B": "Iron", "C": "Diamond", "D": "Platinum"}, "C", "Science", "Medium"),
            Question("Who was the first President of the United States?",
                     {"A": "Thomas Jefferson", "B": "Abraham Lincoln", "C": "George Washington", "D": "John Adams"}, "C", "History", "Easy"),
            Question("What does CPU stand for?",
                     {"A": "Central Processing Unit", "B": "Computer Personal Unit", "C": "Central Program Utility", "D": "Core Processing Unit"}, "A", "Technology", "Easy"),
            Question("Capital of France?", {"A": "Paris", "B": "London", "C": "Rome", "D": "Berlin"}, "A", "Geography", "Easy"),
            Question("Largest ocean on Earth?", {"A": "Atlantic", "B": "Indian", "C": "Pacific", "D": "Arctic"}, "C", "Geography", "Medium"),
            Question("Which gas do plants use for photosynthesis?", {"A": "Oxygen", "B": "Carbon Dioxide", "C": "Nitrogen", "D": "Hydrogen"}, "B", "Science", "Easy"),
            Question("National animal of India?", {"A": "Lion", "B": "Tiger", "C": "Elephant", "D": "Peacock"}, "B", "General", "Easy"),
            Question("Who wrote 'Hamlet'?", {"A": "Shakespeare", "B": "Hemingway", "C": "Dickens", "D": "Tolstoy"}, "A", "Literature", "Medium"),
            Question("Fastest land animal?", {"A": "Lion", "B": "Tiger", "C": "Cheetah", "D": "Leopard"}, "C", "General", "Easy"),
            Question("Which element has the atomic number 1?", {"A": "Hydrogen", "B": "Helium", "C": "Oxygen", "D": "Carbon"}, "A", "Science", "Easy"),
            Question("Mount Everest is located in which country?", {"A": "China", "B": "Nepal", "C": "India", "D": "Bhutan"}, "B", "Geography", "Medium"),
            Question("Who painted the Mona Lisa?", {"A": "Van Gogh", "B": "Picasso", "C": "Leonardo da Vinci", "D": "Michelangelo"}, "C", "Art", "Medium"),
            Question("What is the boiling point of water in Celsius?", {"A": "90", "B": "100", "C": "80", "D": "120"}, "B", "Science", "Easy"),
            Question("National sport of India?", {"A": "Hockey", "B": "Cricket", "C": "Kabaddi", "D": "Football"}, "A", "Sports", "Medium"),
            Question("Which country is known as the Land of the Rising Sun?", {"A": "China", "B": "Japan", "C": "Korea", "D": "Thailand"}, "B", "Geography", "Easy"),
            Question("Largest desert in the world?", {"A": "Sahara", "B": "Gobi", "C": "Thar", "D": "Arctic"}, "A", "Geography", "Medium"),
            Question("H2O is the chemical formula for what?", {"A": "Oxygen", "B": "Hydrogen", "C": "Water", "D": "Helium"}, "C", "Science", "Easy"),
            Question("Microsoft was founded by?", {"A": "Steve Jobs", "B": "Bill Gates", "C": "Elon Musk", "D": "Mark Zuckerberg"}, "B", "Technology", "Easy"),
            Question("How many players are in a cricket team?", {"A": "10", "B": "11", "C": "12", "D": "9"}, "B", "Sports", "Easy"),
            Question("Fastest bird?", {"A": "Eagle", "B": "Falcon", "C": "Crow", "D": "Pigeon"}, "B", "General", "Medium"),
            Question("Currency of Japan?", {"A": "Yuan", "B": "Yen", "C": "Dollar", "D": "Won"}, "B", "Geography", "Easy"),
            Question("The Sun is a?", {"A": "Planet", "B": "Star", "C": "Asteroid", "D": "Comet"}, "B", "Science", "Easy"),
            Question("First man on the Moon?", {"A": "Neil Armstrong", "B": "Buzz Aldrin", "C": "Yuri Gagarin", "D": "Michael Collins"}, "A", "History", "Medium")
        ]

    def run_quiz(self):
        print("\n===== QUIZ START =====")
        self.load_questions()
        for i, q in enumerate(self.questions):
            print(f"\nQ{i+1}: {q.text}")
            for key, val in q.options.items():
                print(f"{key}) {val}")
            ans = input("Enter Answer (A/B/C/D): ").upper()
            self.user_answers.append((q, ans))

        self.show_results()

    def show_results(self):
        score = 0
        category_stats = {}
        difficulty_stats = {}

        for q, ans in self.user_answers:
            category_stats.setdefault(q.category, {"correct": 0, "total": 0})
            difficulty_stats.setdefault(q.difficulty, {"correct": 0, "total": 0})

            category_stats[q.category]["total"] += 1
            difficulty_stats[q.difficulty]["total"] += 1

            if ans == q.correct_answer:
                score += 1
                category_stats[q.category]["correct"] += 1
                difficulty_stats[q.difficulty]["correct"] += 1

        # Save score in database
        cur.execute("INSERT INTO results VALUES (?,?,?)", (self.username, score, str(datetime.now())))
        conn.commit()

        percentage = (score / len(self.questions)) * 100

        print("\n===== FINAL RESULT =====")
        print(f"Score: {score}/{len(self.questions)}")
        print(f"Percentage: {percentage:.2f}%")

        # Feedback
        if percentage >= 80:
            print("Feedback: 🌟 Excellent!")
        elif percentage >= 50:
            print("Feedback: 👍 Good Job!")
        else:
            print("Feedback: 📚 Needs Improvement")

        # Category & Difficulty Analysis
        print("\nCategory-wise Performance:")
        for c in category_stats:
            correct = category_stats[c]["correct"]
            total = category_stats[c]["total"]
            print(f"{c}: {correct}/{total} correct")

        print("\nDifficulty-wise Performance:")
        for d in difficulty_stats:
            correct = difficulty_stats[d]["correct"]
            total = difficulty_stats[d]["total"]
            print(f"{d}: {correct}/{total} correct")

        # Plot Graphs
        self.plot_graphs(category_stats, difficulty_stats, score, len(self.questions))

    def plot_graphs(self, category_stats, difficulty_stats, score, total):
        # Category Bar Chart
        categories = list(category_stats.keys())
        cat_percent = [(category_stats[c]["correct"]/category_stats[c]["total"])*100 for c in categories]

        plt.figure(figsize=(10,5))
        plt.bar(categories, cat_percent, color='skyblue')
        plt.title("Category-wise Performance (%)")
        plt.ylabel("Accuracy (%)")
        plt.ylim(0,100)
        plt.show()

        # Difficulty Bar Chart
        difficulties = list(difficulty_stats.keys())
        diff_percent = [(difficulty_stats[d]["correct"]/difficulty_stats[d]["total"])*100 for d in difficulties]

        plt.figure(figsize=(7,5))
        plt.bar(difficulties, diff_percent, color='orange')
        plt.title("Difficulty-wise Performance (%)")
        plt.ylabel("Accuracy (%)")
        plt.ylim(0,100)
        plt.show()

        # Overall Pie Chart
        plt.figure(figsize=(6,6))
        plt.pie([score, total-score], labels=["Correct","Wrong"], autopct="%1.1f%%", colors=["green","red"])
        plt.title("Overall Performance")
        plt.show()


# ---------------- USER LOGIN/REGISTER ----------------
def register():
    print("\n=== REGISTER ===")
    username = input("Enter username: ")
    password = input("Enter password: ")
    try:
        cur.execute("INSERT INTO users VALUES (?,?)", (username, password))
        conn.commit()
        print("✅ Registration successful!")
    except:
        print("❌ Username already exists!")


def login():
    print("\n=== LOGIN ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cur.fetchone()
    if user:
        print("✅ Login successful!")
        return username
    else:
        print("❌ Invalid credentials!")
        return None


# ---------------- MAIN MENU ----------------
while True:
    print("\n===== ONLINE QUIZ SYSTEM =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")
    if choice == "1":
        register()
    elif choice == "2":
        user = login()
        if user:
            quiz = QuizSystem(user)
            quiz.run_quiz()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")