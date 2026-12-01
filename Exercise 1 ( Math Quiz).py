from tkinter import *

root = Tk()
root.title("Arithmetic Quiz")
root.geometry("400x490")
root.resizable(False, False)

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

def displayProblem(num1, op, num2, qnum):
    c.itemconfig(questionText, text="Question " + str(qnum) + " of 10")
    c.itemconfig(problemText, text=str(num1) + " " + op + " " + str(num2) + " =")
    answerEntry.delete(0, END)
    answerEntry.focus()

def isCorrect(userAnswer, correctAnswer, attempt):
    if userAnswer == correctAnswer:
        if attempt == 1:
            c.itemconfig(feedbackText, text="Correct! +10 points", fill="dark green")
        else:
            c.itemconfig(feedbackText, text="Correct! +5 points", fill="dark green")
        return True
    else:
        if attempt == 1:
            c.itemconfig(feedbackText, text="Wrong. Try again!", fill="dark red")
        else:
            c.itemconfig(feedbackText, text="Wrong. The answer was " + str(correctAnswer), fill="dark red")
        return False

def displayResults(score):
    if score > 90:
        rank = "A+"
    elif score >= 80:
        rank = "A"
    elif score >= 70:
        rank = "B"
    elif score >= 60:
        rank = "C"
    elif score >= 50:
        rank = "D"
    else:
        rank = "F"

    c.itemconfig(finalScoreText, text="Your score: " + str(score) + " / 100")
    c.itemconfig(rankText, text="Rank: " + rank)
    show(resultItems)

def startQuiz(chosenLevel):
    global level, score, qnum
    level = chosenLevel
    score = 0
    qnum = 0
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
    attempt = 1
    num1 = randomInt(level)
    num2 = randomInt(level)
    op = decideOperation()
    if op == "+":
        answer = num1 + num2
    else:
        answer = num1 - num2
    displayProblem(num1, op, num2, qnum)

def submit(event=None):
    global score, attempt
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
        c.itemconfig(scoreText, text="Score: " + str(score))
        nextQuestion()
    elif attempt == 1:
        attempt = 2
        answerEntry.delete(0, END)
    else:
        nextQuestion()

menuTitle = c.create_text(200, 130, text="DIFFICULTY LEVEL", font=("Arial", 22, "bold")) # Help was taken from AI
easyButton = Button(root, bg="black", fg="white", text="1. Easy", width=20, command=startEasy)
moderateButton = Button(root, bg="black", fg="white", text="2. Moderate", width=20, command=startModerate)
advancedButton = Button(root, bg="black", fg="white", text="3. Advanced", width=20, command=startAdvanced)
menuItems = [menuTitle,
             c.create_window(200, 200, window=easyButton),
             c.create_window(200, 250, window=moderateButton),
             c.create_window(200, 300, window=advancedButton)]

questionText = c.create_text(200, 50, text="", font=("Arial", 14, "bold"))
scoreText = c.create_text(200, 85, text="Score: 0", font=("Arial", 14, "bold"))
problemText = c.create_text(200, 170, text="", font=("Arial", 32, "bold"))
answerEntry = Entry(root, font=("Arial", 18), width=8, justify="center")
answerEntry.bind("<Return>", submit)
submitButton = Button(root, bg="black", fg="white", text="Submit", width=12, command=submit)
feedbackText = c.create_text(200, 370, text="", font=("Arial", 14, "bold"), width=360)
quizItems = [questionText, scoreText, problemText, feedbackText,
             c.create_window(200, 240, window=answerEntry),
             c.create_window(200, 300, window=submitButton)]

resultTitle = c.create_text(200, 100, text="QUIZ COMPLETE", font=("Arial", 22, "bold"))
finalScoreText = c.create_text(200, 170, text="", font=("Arial", 18, "bold"))
rankText = c.create_text(200, 230, text="", font=("Arial", 32, "bold"))
playAgainText = c.create_text(200, 300, text="Would you like to play again?", font=("Arial", 14, "bold"))
yesButton = Button(root, bg="black", fg="white", text="Yes", width=10, command=displayMenu)
noButton = Button(root, bg="black", fg="white", text="No", width=10, command=root.destroy)
resultItems = [resultTitle, finalScoreText, rankText, playAgainText,
               c.create_window(140, 350, window=yesButton),
               c.create_window(260, 350, window=noButton)]

displayMenu()
root.mainloop()