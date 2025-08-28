import tkinter as tk
from tkinter import messagebox
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Uttar Pradesh", "Delhi", "Goa"],
        "answer": "Delhi"
    },
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "Who wrote 'Srimad Bhagavad Gita'?",
        "options": ["Maharishi Veda Vyasa", "Tulsi Das", "Munshi Premchand", "Kabir"],
        "answer": "Maharishi Veda Vyasa"
    },
    { "question": "Who is the current president of India?",
        "options": ["Shri Ram Nath Kovind", "Droupadi Murmu", "A.P.J. Abdul Kalam", "Dr. Zakir Husain"],
        "answer": "Droupadi Murmu"
    },
    {
        "question": "What is the colour of sky?",
        "options": ["Blue", "Red","Yellow","Green"],
        "answer": "Blue"
    },
    {
        "question": "What is the capital of Uttar Pradesh?",
        "options": ["Lucknow", "Mirzapur","Prayagraj","Bihar"],
        "answer": "Lucknow"
    },
    {
        "question": "When India won the first world cup?",
        "options": ["2024", "1983","2006","2000"],
        "answer": "1983"
    },
    {
        "question": "Who is the father of python?",
        "options": ["Guido Van Rossum", "Dennis Ritchie","James Gosling","Bjarne Stroustrup"],
        "answer": "Guido Van Rossum"
    },
    {   "question": "What is the full form of GUI?",
        "options": ["Graphical User Interface", "Graphical Use Interface","Graphic User Interface","Graphic user Internet"],
        "answer": "Graphical User Interface"

    }
]
current_question = 0
score = 0


def load_question():
    global current_question
    question_label.config(text=questions[current_question]["question"])
    option1.config(text=questions[current_question]["options"][0])
    option2.config(text=questions[current_question]["options"][1])
    option3.config(text=questions[current_question]["options"][2])
    option4.config(text=questions[current_question]["options"][3])

def check_answer(selected_option):
    global current_question, score
    
    if selected_option == questions[current_question]["answer"]:
        score += 1
        messagebox.showinfo("Correct!", "Your answer is correct!")
    else:
        correct_answer = questions[current_question]["answer"]
        messagebox.showinfo("Incorrect!", f"Wrong answer.\nThe correct answer is: {correct_answer}")
    
    current_question += 1
    
    if current_question < len(questions):
        load_question()
    else:
        show_result()

def show_result():
    result = f"You've completed the quiz!\nYour score: {score}/{len(questions)}"
    messagebox.showinfo("Quiz Result", result)
    root.quit()


root = tk.Tk()
root.title("Quiz Application")
root.geometry("500x600")

text_label=tk.Label(root,text="WELCOME TO MY QUIZ",font=("Algerian",30))
text_label.pack()

question_label = tk.Label(root, text="", font=("Britannic Bold", 30), wraplength=380, justify="center",relief="sunken",bg="light yellow")
question_label.pack(padx=50,pady=60)


option1 = tk.Button(root, text="", font=("Comic Sans MS", 18), command=lambda: check_answer(option1.cget("text")),bg="light blue",relief="ridge")
option1.pack(fill="both", padx=20, pady=5)

option2 = tk.Button(root, text="", font=("Comic Sans MS", 18), command=lambda: check_answer(option2.cget("text")),bg="light pink",relief="ridge")
option2.pack(fill="both", padx=20, pady=5)

option3 = tk.Button(root, text="", font=("Comic Sans MS", 18), command=lambda: check_answer(option3.cget("text")),bg="red",relief="ridge")
option3.pack(fill="both", padx=20, pady=5)

option4 = tk.Button(root, text="", font=("Comic Sans MS", 18), command=lambda: check_answer(option4.cget("text")),bg="light green",relief="ridge")
option4.pack(fill="both", padx=20, pady=5)


load_question()

root.mainloop()