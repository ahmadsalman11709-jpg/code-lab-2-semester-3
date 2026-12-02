from tkinter import *
import winsound

file = open("randomJokes.txt")
lines = file.readlines()
file.close()

count = 0


def tell_joke(event=None):
    global punchline, count
    count = count + 1
    line = lines.pop(0)
    lines.append(line)
    setup, punchline = line.split("?")
    punchline = punchline.strip()
    canvas.itemconfig(setup_text, text=setup + "?")
    canvas.itemconfig(punch_text, text="")
    canvas.itemconfig(count_text, text="Joke #" + str(count))
    b2.config(state=NORMAL)


def show_punchline(event=None):
    if b2["state"] == NORMAL:
        canvas.itemconfig(punch_text, text=punchline)
        b2.config(state=DISABLED, bg="black")
    winsound.PlaySound("laugh.wav", winsound.SND_FILENAME | winsound.SND_ASYNC) #Help taken from AI 


def quit_app(event=None):
    root.destroy()


def on_enter(event):
    if event.widget["state"] == NORMAL:
        event.widget.config(bg="#2a1a5e")


def on_leave(event):
    event.widget.config(bg="black")


root = Tk()
screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()
root.geometry("500x500+" + str((screen_w - 500) // 2) + "+" + str((screen_h - 500) // 2))
root.resizable(False, False)
root.title("Alexa Joke Assistant")
root.iconbitmap("alexaicon.ico") #icon for the application

background = PhotoImage(file="alexabg.png")
canvas = Canvas(root, width=500, height=500, highlightthickness=0)
canvas.pack()
canvas.create_image(0, 0, image=background, anchor="nw")

canvas.create_text(250, 28, text="ALEXA JOKE ASSISTANT", fill="#e6ccff", font=("Arial", 16, "bold"))

canvas.create_rectangle(30, 112, 470, 212, fill="#14083d", outline="#b266ff", width=2)
canvas.create_rectangle(30, 282, 470, 382, fill="#14083d", outline="#b266ff", width=2)

count_text = canvas.create_text(250, 126, text="", fill="#b266ff", font=("Arial", 10, "bold"))
setup_text = canvas.create_text(250, 166, text="Click the button above to hear a joke", width=400, fill="white", font=("Arial", 14, "bold"))
punch_text = canvas.create_text(250, 332, text="", width=400, fill="white", font=("Arial", 14, "bold"))
canvas.create_text(250, 482, text="Space: next joke   |   Enter: punchline   |   Esc: quit", fill="#c9b3ff", font=("Arial", 9))

b1 = Button(root, text="Alexa tell me a Joke", font=("Arial", 14), bg="black", fg="#7fd4ff", activebackground="#2a1a5e", activeforeground="white", relief="flat", bd=0, takefocus=0, cursor="hand2", command=tell_joke)
b2 = Button(root, text="Show Punchline", font=("Arial", 14), bg="black", fg="#7fd4ff", activebackground="#2a1a5e", activeforeground="white", disabledforeground="#4a6a80", relief="flat", bd=0, takefocus=0, cursor="hand2", state=DISABLED, command=show_punchline)
b3 = Button(root, text="Next Joke", font=("Arial", 14), bg="black", fg="#7fd4ff", activebackground="#2a1a5e", activeforeground="white", relief="flat", bd=0, takefocus=0, cursor="hand2", command=tell_joke)
b4 = Button(root, text="Quit", font=("Arial", 14), bg="black", fg="#7fd4ff", activebackground="#2a1a5e", activeforeground="white", relief="flat", bd=0, takefocus=0, cursor="hand2", command=quit_app)

for b in (b1, b2, b3, b4):
    b.bind("<Enter>", on_enter)
    b.bind("<Leave>", on_leave)

root.bind("<space>", tell_joke)
root.bind("<Return>", show_punchline)
root.bind("<Escape>", quit_app)

canvas.create_window(250, 75, window=b1, width=320, height=42)
canvas.create_window(250, 245, window=b2, width=320, height=42)
canvas.create_window(140, 430, window=b3, width=200, height=42)
canvas.create_window(360, 430, window=b4, width=200, height=42)

root.mainloop()