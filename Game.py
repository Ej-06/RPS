from tkinter import *
window = Tk()
window.geometry("1200x600")
window.title ("RPS")
window.config(background = "peach puff")
title = Label(window, text = "Rock Paper Scissors", bg = "peach puff", fg= "black")
title.place (x=500, y=50 )
title1= Label(window, text = "Your options", bg = "peach puff", fg= "black")


window.mainloop()