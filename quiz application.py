import tkinter as tk
from tkinter import messagebox
import random

# ----------------------------
# QUIZ DATA
# ----------------------------
questions = [
    {
        "q": "Which device is used to connect a computer to a network?",
        "options": ["Router", "Keyboard", "Monitor", "Scanner"],
        "answer": "Router"
    },
    {
        "q": "Which of the following is NOT an operating system?",
        "options": ["Linux", "Windows", "Chrome OS", "Oracle"],
        "answer": "Oracle"
    },
    {
        "q": "What does RAM stand for?",
        "options": [
            "Random Access Memory",
            "Rapid Action Module",
            "Read Access Mode",
            "Run Access Memory"
        ],
        "answer": "Random Access Memory"
    },
    {
        "q": "Which company created the Android OS?",
        "options": ["Google", "Apple", "Samsung", "IBM"],
        "answer": "Google"
    },
    {
        "q": "Which protocol is used to send emails?",
        "options": ["SMTP", "HTTP", "FTP", "SSH"],
        "answer": "SMTP"
    }
]

random.shuffle(questions)

# ----------------------------
# MAIN QUIZ CLASS
# ----------------------------
class QuizGUI:
    def __init__(self, root):
        self.root = root
        self.score = 0
        self.index = 0

        root.title("Neon Quiz App")
        root.geometry("600x500")
        root.configure(bg="#0A0F1F")  # dark background

        # Title
        self.title = tk.Label(
            root,
            text="🧠 Neon Quiz Application",
            font=("Arial", 22, "bold"),
            fg="#00FF9C",
            bg="#0A0F1F"
        )
        self.title.pack(pady=20)

        # Question Box
        self.question_label = tk.Label(
            root,
            text="",
            font=("Arial", 16),
            wraplength=500,
            fg="#FFFFFF",
            bg="#0A0F1F"
        )
        self.question_label.pack(pady=30)

        # Option Buttons
        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(
                root,
                text="",
                font=("Arial", 14, "bold"),
                bg="#121826",
                fg="#07F2F2",
                activebackground="#00FF9C",
                activeforeground="black",
                width=30,
                bd=0,
                relief="flat",
                highlightthickness=3,
                highlightcolor="#00FF9C"
            )
            btn.pack(pady=8)
            self.option_buttons.append(btn)

        self.load_question()

    # Load next question
    def load_question(self):
        if self.index >= len(questions):
            self.end_quiz()
            return

        q_data = questions[self.index]
        self.question_label.config(text=f"Q{self.index+1}: {q_data['q']}")

        for i, opt in enumerate(q_data["options"]):
            self.option_buttons[i].config(
                text=opt,
                command=lambda selected=opt: self.check_answer(selected)
            )

    # Answer checking
    def check_answer(self, selected):
        correct = questions[self.index]["answer"]
        if selected == correct:
            self.score += 1

        self.index += 1
        self.load_question()

    # Quiz end screen
    def end_quiz(self):
        for btn in self.option_buttons:
            btn.pack_forget()

        self.question_label.config(
            text=f"🎉 Quiz Completed!\n\nYour Score: {self.score}/{len(questions)}",
            font=("Arial", 18, "bold"),
            fg="#00FF9C"
        )

        retry = tk.Button(
            self.root,
            text="Restart Quiz",
            font=("Arial", 16, "bold"),
            bg="#00FF9C",
            fg="black",
            width=20,
            command=self.restart_quiz
        )
        retry.pack(pady=30)

    # Restart quiz
    def restart_quiz(self):
        self.score = 0
        self.index = 0
        random.shuffle(questions)

        for btn in self.option_buttons:
            btn.pack(pady=8)

        self.load_question()


# ----------------------------
# RUN APP
# ----------------------------
root = tk.Tk()
app = QuizGUI(root)
root.mainloop()


