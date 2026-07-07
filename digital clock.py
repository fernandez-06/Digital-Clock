import tkinter
from time import strftime

window = tkinter.Tk()
window.title('Digital Clock')



def time_and_date():
    show = strftime('%A %m %y \n %H:%M:%S %p')
    label.config(text = show)
    label.after(1000,time_and_date)


label = tkinter.Label(window,font = ('Times New Roman',40,'bold'),background = 'gray5',foreground = 'turquoise1')
label.pack(anchor = 'center')

time_and_date()



window.mainloop()
