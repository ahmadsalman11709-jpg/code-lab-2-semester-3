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

bestScore = 0 # best score is saved here while the program is open
screen = "menu"

def roundBox(x1, y1, x2, y2, r):
    points = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
              x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
              x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return c.create_polygon(points, smooth=True, fill="white", outline="#4b2a7b", width=3)

def show(items):
    for item in menuItems + quizItems + resultItems:
        c.itemconfig(item, state=HIDDEN)
    for item in items:
        c.itemconfig(item, state=NORMAL)

def displayMenu():
    global screen
    screen = "menu"
    c.itemconfig(bestMenuText, text="Best score: " + str(bestScore) + " / 100")
    show(menuItems)

def formatTime(seconds): 
    minutes = seconds // 60
    secs = seconds % 60
    if secs < 10:
        return str(minutes) + ":0" + str(secs)
    else:
        return str(minutes) + ":" + str(secs)

def updateTimer(): 
    global timerJob
    seconds = int(root.tk.call("clock", "seconds")) - startTime
    c.itemconfig(timerText, text="Time: " + formatTime(seconds))
    timerJob = root.after(1000, updateTimer)

def stopTimer(): 
    root.after_cancel(timerJob)

def confirmMenu():
    if messagebox.askyesno("Back to Menu", "Your progress will be lost. Go back to the menu?"):
        stopTimer()
        displayMenu()

def confirmQuit():
    if messagebox.askyesno("Quit", "Are you sure you want to quit?"):
        root.destroy()

def hoverOn(event):
    event.widget.config(bg="#4b2a7b")

def hoverOff(event):
    event.widget.config(bg="black")

def menuKey(event):
    if screen == "menu":
        if event.char == "1":
            startEasy()
        elif event.char == "2":
            startModerate()
        elif event.char == "3":
            startAdvanced()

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
        answerEntry.config(bg="white")
    else:
        c.itemconfig(attemptText, text="Attempt 2 of 2 (5 points)")
        answerEntry.config(bg="#ffe0e0")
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
    global bestScore, screen
    screen = "results"

    totalSeconds = int(root.tk.call("clock", "seconds")) - startTime # how many seconds the quiz took
    stopTimer()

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

    if score > bestScore: # best score only changes when the new score is higher
        bestScore = score
        c.itemconfig(bestText, text="New best score!", fill="#d6336c")
    else:
        c.itemconfig(bestText, text="Best score: " + str(bestScore) + " / 100", fill="black")

    c.itemconfig(resultLevelText, text="Level: " + levelName) 
    c.itemconfig(finalScoreText, text="Your score: " + str(score) + " / 100")
    c.itemconfig(correctCountText, text="Correct answers: " + str(correctCount) + " / 10") 
    c.itemconfig(timeResultText, text="Time taken: " + formatTime(totalSeconds))
    c.itemconfig(rankText, text="Rank: " + rank, fill=color) # rank colour changes with the grade
    c.itemconfig(messageText, text=message) 
    show(resultItems)

def startQuiz(chosenLevel):
    global level, score, qnum, correctCount, levelName, streak, startTime, screen
    screen = "quiz"
    level = chosenLevel
    score = 0 # reset everything for the new game
    qnum = 0
    correctCount = 0 
    streak = 0 # streak  are added and starts at 0 for every new quiz
    if level == 1:
        levelName = "Easy"
    elif level == 2:
        levelName = "Moderate"
    else:
        levelName = "Advanced"
    c.itemconfig(levelText, text="Level: " + levelName)
    c.itemconfig(scoreText, text="Score: 0")
    c.itemconfig(streakText, text="Streak: 0")
    c.itemconfig(feedbackText, text="")
    startTime = int(root.tk.call("clock", "seconds")) 
    updateTimer()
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
    global score, attempt, correctCount, streak
    try:
        userAnswer = int(answerEntry.get())
    except:
        c.itemconfig(feedbackText, text="Please enter a whole number", fill="dark red")
        return

    if isCorrect(userAnswer, answer, attempt):
        if attempt == 1:
            score = score + 10
            streak = streak + 1 
        else:
            score = score + 5
            streak = 0 
        correctCount = correctCount + 1 
        c.itemconfig(scoreText, text="Score: " + str(score))
        c.itemconfig(streakText, text="Streak: " + str(streak))
        nextQuestion()
    elif attempt == 1:
        attempt = 2
        streak = 0 
        c.itemconfig(streakText, text="Streak: 0")
        displayProblem(num1, op, num2, qnum, attempt)
    else:
        nextQuestion()

menuCard = roundBox(30, 30, 370, 450, 25)
menuHeading = c.create_text(200, 75, text="ARITHMETIC QUIZ", font=("Arial", 22, "bold"), fill="#4b2a7b")
menuTitle = c.create_text(200, 110, text="DIFFICULTY LEVEL", font=("Arial", 15, "bold"), fill="#d6336c") # Help was taken from AI
menuInstruction = c.create_text(200, 142, text="Click a level or press 1, 2 or 3", font=("Arial", 10, "bold")) 
easyButton = Button(root, bg="black", fg="white", text="1. Easy (1 digit)", width=24, command=startEasy)
moderateButton = Button(root, bg="black", fg="white", text="2. Moderate (2 digits)", width=24, command=startModerate)
advancedButton = Button(root, bg="black", fg="white", text="3. Advanced (4 digits)", width=24, command=startAdvanced)
bestMenuText = c.create_text(200, 345, text="", font=("Arial", 12, "bold"), fill="#4b2a7b")
quitButton = Button(root, bg="black", fg="white", text="Quit", width=10, command=confirmQuit)
menuItems = [menuCard, menuHeading, menuTitle, menuInstruction, bestMenuText,
             c.create_window(200, 195, window=easyButton),
             c.create_window(200, 245, window=moderateButton),
             c.create_window(200, 295, window=advancedButton),
             c.create_window(200, 400, window=quitButton)]

headerCard = roundBox(20, 10, 380, 125, 20)
problemCard = roundBox(20, 140, 380, 355, 20)
feedbackCard = roundBox(50, 368, 350, 408, 15)

levelText = c.create_text(110, 28, text="", font=("Arial", 12, "bold"), fill="#4b2a7b") 
timerText = c.create_text(290, 28, text="Time: 0:00", font=("Arial", 12, "bold"), fill="#4b2a7b")
questionText = c.create_text(200, 54, text="", font=("Arial", 14, "bold"))
scoreText = c.create_text(110, 82, text="Score: 0", font=("Arial", 16, "bold"), fill="#d6336c")
streakText = c.create_text(290, 82, text="Streak: 0", font=("Arial", 16, "bold"), fill="#d6336c")
progressBoxes = []
for i in range(10):
    boxX = 62 + i * 28
    progressBoxes.append(c.create_rectangle(boxX, 102, boxX + 24, 114, fill="white", outline="#4b2a7b")) #help was taken from AI
problemText = c.create_text(200, 185, text="", font=("Arial", 36, "bold"))
answerEntry = Entry(root, font=("Arial", 20), width=8, justify="center", relief="solid", bd=2)
answerEntry.bind("<Return>", submit) # pressing Enter does the same as Submit
attemptText = c.create_text(200, 285, text="", font=("Arial", 12, "bold")) 
submitButton = Button(root, bg="black", fg="white", text="Submit", width=12, command=submit)
feedbackText = c.create_text(200, 388, text="", font=("Arial", 13, "bold"), width=280)
instructionText = c.create_text(200, 430, text="Type your answer and press Submit or Enter", font=("Arial", 10, "bold")) 
menuButton = Button(root, bg="black", fg="white", text="Back to Menu", width=12, command=confirmMenu) 
quizItems = [headerCard, problemCard, feedbackCard,
             levelText, timerText, questionText, scoreText, streakText,
             problemText, attemptText, feedbackText, instructionText,
             c.create_window(200, 245, window=answerEntry),
             c.create_window(200, 322, window=submitButton),
             c.create_window(200, 462, window=menuButton)] + progressBoxes

resultCard = roundBox(25, 20, 375, 460, 25)
resultTitle = c.create_text(200, 65, text="QUIZ COMPLETE", font=("Arial", 22, "bold"), fill="#4b2a7b")
resultLevelText = c.create_text(200, 105, text="", font=("Arial", 14, "bold")) 
finalScoreText = c.create_text(200, 140, text="", font=("Arial", 18, "bold"), fill="#d6336c")
correctCountText = c.create_text(200, 172, text="", font=("Arial", 13, "bold")) 
timeResultText = c.create_text(200, 198, text="", font=("Arial", 13, "bold"))
rankText = c.create_text(200, 245, text="", font=("Arial", 34, "bold"))
messageText = c.create_text(200, 290, text="", font=("Arial", 14, "bold")) 
bestText = c.create_text(200, 320, text="", font=("Arial", 13, "bold"))
playAgainText = c.create_text(200, 365, text="Would you like to play again?", font=("Arial", 14, "bold"))
yesButton = Button(root, bg="black", fg="white", text="Yes", width=10, command=displayMenu)
noButton = Button(root, bg="black", fg="white", text="No", width=10, command=root.destroy)
resultItems = [resultCard, resultTitle, resultLevelText, finalScoreText, correctCountText, timeResultText,
               rankText, messageText, bestText, playAgainText,
               c.create_window(140, 412, window=yesButton),
               c.create_window(260, 412, window=noButton)]

for b in [easyButton, moderateButton, advancedButton, quitButton, submitButton, menuButton, yesButton, noButton]:
    b.config(font=("Arial", 11, "bold"), relief=FLAT, cursor="hand2", pady=4,
             activebackground="#4b2a7b", activeforeground="white")
    b.bind("<Enter>", hoverOn)
    b.bind("<Leave>", hoverOff)

root.bind("<Key>", menuKey)

displayMenu()
root.mainloop()