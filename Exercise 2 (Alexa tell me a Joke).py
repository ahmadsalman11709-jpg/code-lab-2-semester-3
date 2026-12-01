from tkinter import *

file = open("randomJokes.txt")
lines = file.readlines()
file.close()


def tell_joke():
    global punchline
    line = lines.pop(0)
    lines.append(line)
    setup, punchline = line.split("?")
    canvas.itemconfig(setup_text, text=setup + "?")
    canvas.itemconfig(punch_text, text="")


def show_punchline():
    canvas.itemconfig(punch_text, text=punchline)


root = Tk()
root.geometry("500x500")
root.title("Alexa Joke Assistant")
root.iconbitmap("alexaicon.ico") #icon for the application

background = PhotoImage(file="alexabg.png")
canvas = Canvas(root, width=500, height=500)
canvas.pack()
canvas.create_image(0, 0, image=background, anchor="nw")

setup_text = canvas.create_text(250, 120, text="", width=460, fill="white", font=("Arial", 14, "bold"))
punch_text = canvas.create_text(250, 292, text="", width=460, fill="white", font=("Arial", 14, "bold"))

b1 = Button(root, text="Alexa tell me a Joke", font=("Arial", 14), bg="black", fg="#7fd4ff", command=tell_joke)
b2 = Button(root, text="Show Punchline", font=("Arial", 14), bg="black", fg="#7fd4ff", command=show_punchline)
b3 = Button(root, text="Next Joke", font=("Arial", 14), bg="black", fg="#7fd4ff", command=tell_joke)
b4 = Button(root, text="Quit", font=("Arial", 14), bg="black", fg="#7fd4ff", command=root.destroy)

canvas.create_window(250, 35, window=b1, width=300, height=45)
canvas.create_window(250, 205, window=b2, width=300, height=45)
canvas.create_window(250, 380, window=b3, width=300, height=45)
canvas.create_window(250, 445, window=b4, width=300, height=45)

root.mainloop()