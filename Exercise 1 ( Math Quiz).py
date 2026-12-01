from tkinter import *
from tkinter import messagebox 
import winsound # for the beep sounds 

root = Tk()
root.title("Arithmetic Quiz")
root.resizable(False, False) 

w = 400 #puts the window in the middle
h = 490
x = (root.winfo_screenwidth() - w) // 2
y = (root.winfo_screenheight() - h) // 2
root.geometry(str(w) + "x" + str(h) + "+" + str(x) + "+" + str(y))

root.iconbitmap("icon.ico") # Icon was added 

bgImage = PhotoImage(file="background.png") 
c = Canvas(root, width=400, height=490, highlightthickness=0) 
c.pack()
c.create_image(0, 0, image=bgImage, anchor=NW) 

def show(items):
    for item in menuItems + quizItems + resultItems:
        c.itemconfig(item, state=HIDDEN)
    for item in items:
        c.itemconfig(item, state=NORMAL)

def displayMenu():
    show(menuItems)

def confirmMenu():
    if messagebox.askyesno("Back to Menu", "Your progress will be lost. Go back to the menu?"):
        displayMenu()

def confirmQuit():
    if messagebox.askyesno("Quit", "Are you sure you want to quit?"):
        root.destroy()

def hoverOn(event):
    event.widget.config(bg="#4b2a7b")

def hoverOff(event):
    event.widget.config(bg="black")

def updateProgress(qnum):
    for i in range(10):
        if i < qnum - 1:
            c.itemconfig(progressBoxes[i], fill="#4b2a7b")
        elif i == qnum - 1:
            c.itemconfig(progressBoxes[i], fill="#ff6fa5")
        else:
            c.itemconfig(progressBoxes[i], fill="white")

def randomNumber(low, high):# Help was taken from AI
    now = int(root.tk.call("clock", "microseconds"))
    return low + now % (high - low + 1)

def randomInt(level):
    if level == 1:
        return randomNumber(1, 9)
    elif level == 2:
        return randomNumber(10, 99)
    else:
        return randomNumber(1000, 9999)
    
def decideOperation():
    if randomNumber(0, 1) == 0:
        return "+"
    else:
        return "-"

def displayProblem(num1, op, num2, qnum, attempt):
    c.itemconfig(questionText, text="Question " + str(qnum) + " of 10")
    c.itemconfig(problemText, text=str(num1) + " " + op + " " + str(num2) + " =")
    if attempt == 1: # tells the user which try they are on
        c.itemconfig(attemptText, text="Attempt 1 of 2 (10 points)")
    else:
        c.itemconfig(attemptText, text="Attempt 2 of 2 (5 points)")
    updateProgress(qnum)
    answerEntry.delete(0, END) 
    answerEntry.focus() 

def isCorrect(userAnswer, correctAnswer, attempt):
    if userAnswer == correctAnswer:
        if attempt == 1:
            c.itemconfig(feedbackText, text="Correct! +10 points", fill="dark green")
        else:
            c.itemconfig(feedbackText, text="Correct! +5 points", fill="dark green")
        root.update() 
        winsound.Beep(800, 300) # two high beeps for a right answer
        winsound.Beep(1200, 400)
        return True
    else:
        if attempt == 1:
            c.itemconfig(feedbackText, text="Wrong. Try again!", fill="dark red")
        else:
            c.itemconfig(feedbackText, text="Wrong. The answer was " + str(correctAnswer), fill="dark red")
        root.update() 
        winsound.Beep(300, 850) # one low beep for a wrong answer
        return False

def displayResults(score):
    if score > 90:
        rank = "A+"
        message = "Outstanding!"
        color = "dark green"
    elif score >= 80:
        rank = "A"
        message = "Excellent work!"
        color = "dark green"
    elif score >= 70:
        rank = "B"
        message = "Good job!"
        color = "dark orange"
    elif score >= 60:
        rank = "C"
        message = "Not bad, keep practising!"
        color = "dark orange"
    elif score >= 50:
        rank = "D"
        message = "You can do better!"
        color = "dark red"
    else:
        rank = "F"
        message = "Keep practising and try again!"
        color = "dark red"

    c.itemconfig(resultLevelText, text="Level: " + levelName) 
    c.itemconfig(finalScoreText, text="Your score: " + str(score) + " / 100")
    c.itemconfig(correctCountText, text="Correct answers: " + str(correctCount) + " / 10") 
    c.itemconfig(rankText, text="Rank: " + rank, fill=color) # rank colour changes with the grade
    c.itemconfig(messageText, text=message) 
    show(resultItems)

def startQuiz(chosenLevel):
    global level, score, qnum, correctCount, levelName
    level = chosenLevel
    score = 0 # reset everything for the new game
    qnum = 0
    correctCount = 0 
    if level == 1:
        levelName = "Easy"
    elif level == 2:
        levelName = "Moderate"
    else:
        levelName = "Advanced"
    c.itemconfig(levelText, text="Level: " + levelName)
    c.itemconfig(scoreText, text="Score: 0")
    c.itemconfig(feedbackText, text="")
    show(quizItems)
    nextQuestion()

def startEasy():
    startQuiz(1)

def startModerate():
    startQuiz(2)

def startAdvanced():
    startQuiz(3)

def nextQuestion():
    global qnum, attempt, num1, num2, op, answer
    qnum = qnum + 1
    if qnum > 10:
        displayResults(score)
        return
    attempt = 1 # every new question starts on the first try
    num1 = randomInt(level)
    num2 = randomInt(level)
    op = decideOperation()
    if op == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2
    displayProblem(num1, op, num2, qnum, attempt)

def submit(event=None):
    global score, attempt, correctCount
    try:
        userAnswer = int(answerEntry.get())
    except:
        c.itemconfig(feedbackText, text="Please enter a whole number", fill="dark red")
        return

    if isCorrect(userAnswer, answer, attempt):
        if attempt == 1:
            score = score + 10
        else:
            score = score + 5
        correctCount = correctCount + 1 
        c.itemconfig(scoreText, text="Score: " + str(score))
        nextQuestion()
    elif attempt == 1:
        attempt = 2
        displayProblem(num1, op, num2, qnum, attempt)
    else:
        nextQuestion()

menuTitleShadow = c.create_text(202, 102, text="DIFFICULTY LEVEL", font=("Arial", 24, "bold"), fill="white") 
menuTitle = c.create_text(200, 100, text="DIFFICULTY LEVEL", font=("Arial", 24, "bold"), fill="#4b2a7b") # Help was taken from AI
menuInstruction = c.create_text(200, 145, text="Click a level to start. 10 questions per quiz.", font=("Arial", 11, "bold")) 
easyButton = Button(root, bg="black", fg="white", text="1. Easy (1 digit)", width=22, command=startEasy)
moderateButton = Button(root, bg="black", fg="white", text="2. Moderate (2 digits)", width=22, command=startModerate)
advancedButton = Button(root, bg="black", fg="white", text="3. Advanced (4 digits)", width=22, command=startAdvanced)
quitButton = Button(root, bg="black", fg="white", text="Quit", width=10, command=confirmQuit)
menuItems = [menuTitleShadow, menuTitle, menuInstruction,
             c.create_window(200, 200, window=easyButton),
             c.create_window(200, 250, window=moderateButton),
             c.create_window(200, 300, window=advancedButton),
             c.create_window(200, 370, window=quitButton)]

levelText = c.create_text(200, 25, text="", font=("Arial", 12, "bold"), fill="#4b2a7b") 
questionText = c.create_text(200, 55, text="", font=("Arial", 14, "bold"))
scoreText = c.create_text(200, 85, text="Score: 0", font=("Arial", 16, "bold"), fill="#d6336c")
progressBoxes = []
for i in range(10):
    boxX = 62 + i * 28
    progressBoxes.append(c.create_rectangle(boxX, 105, boxX + 24, 117, fill="white", outline="#4b2a7b")) #help was taken from AI
problemText = c.create_text(200, 165, text="", font=("Arial", 34, "bold"))
answerEntry = Entry(root, font=("Arial", 18), width=8, justify="center", relief="solid", bd=2)
answerEntry.bind("<Return>", submit) # pressing Enter does the same as Submit
attemptText = c.create_text(200, 258, text="", font=("Arial", 12, "bold")) 
submitButton = Button(root, bg="black", fg="white", text="Submit", width=12, command=submit)
feedbackText = c.create_text(200, 355, text="", font=("Arial", 14, "bold"), width=360)
instructionText = c.create_text(200, 405, text="Type your answer and press Submit or Enter", font=("Arial", 11, "bold")) 
menuButton = Button(root, bg="black", fg="white", text="Back to Menu", width=12, command=confirmMenu) 
quizItems = [levelText, questionText, scoreText, problemText, attemptText, feedbackText, instructionText,
             c.create_window(200, 222, window=answerEntry),
             c.create_window(200, 298, window=submitButton),
             c.create_window(200, 450, window=menuButton)] + progressBoxes

resultTitleShadow = c.create_text(202, 72, text="QUIZ COMPLETE", font=("Arial", 24, "bold"), fill="white")
resultTitle = c.create_text(200, 70, text="QUIZ COMPLETE", font=("Arial", 24, "bold"), fill="#4b2a7b")
resultLevelText = c.create_text(200, 115, text="", font=("Arial", 14, "bold")) 
finalScoreText = c.create_text(200, 150, text="", font=("Arial", 18, "bold"), fill="#d6336c")
correctCountText = c.create_text(200, 185, text="", font=("Arial", 14, "bold")) 
rankText = c.create_text(200, 235, text="", font=("Arial", 32, "bold"))
messageText = c.create_text(200, 280, text="", font=("Arial", 14, "bold")) 
playAgainText = c.create_text(200, 335, text="Would you like to play again?", font=("Arial", 14, "bold"))
yesButton = Button(root, bg="black", fg="white", text="Yes", width=10, command=displayMenu)
noButton = Button(root, bg="black", fg="white", text="No", width=10, command=root.destroy)
resultItems = [resultTitleShadow, resultTitle, resultLevelText, finalScoreText, correctCountText, rankText, messageText, playAgainText,
               c.create_window(140, 385, window=yesButton),
               c.create_window(260, 385, window=noButton)]

for b in [easyButton, moderateButton, advancedButton, quitButton, submitButton, menuButton, yesButton, noButton]:
    b.config(font=("Arial", 11, "bold"), relief=FLAT, cursor="hand2", pady=4,
             activebackground="#4b2a7b", activeforeground="white")
    b.bind("<Enter>", hoverOn)
    b.bind("<Leave>", hoverOff)

displayMenu()
root.mainloop() 