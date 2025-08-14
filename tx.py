from tkinter import *
from tkinter.filedialog import askopenfilename,asksaveasfilename

window=Tk()
window.title("TEXT EDITOR")
window.geometry("600x500")
window.rowconfigure(0,minsize=800,weight=1)
window.columnconfigure(1,minsize=800,weight=1)

def openfile():
    filepath=askopenfilename(filetypes=[("text files",'*.txt'),("all files","*.*")])
    if not filepath:
        return
    else:
        texteditor.delete(1.0,END)
        with open(filepath,"r") as inputfile:
            contained=inputfile.read()
            texteditor.insert(END,contained)
            inputfile.close()
        window.title(filepath)
def savefile():
    filepath=asksaveasfilename(defaultextension="txt",filetypes=[("text files",'*.txt'),("all files","*.*")])
    if not filepath:
        return
    else:
        texteditor.delete(1.0,END)
        with open(filepath,"w")as inputfile:
            text=texteditor.get(1.0,END)
            inputfile.write(text)
            inputfile.close()
        window.title(filepath)
texteditor=Text()
frame=Frame(relief=RAISED,borderwidth=6)
open=Button(frame,text="open",command=openfile)
save=Button(frame,text="save as",command=savefile)
open.grid(row=0,column=0,sticky="ew")
save.grid(row=1,column=0,sticky="ew")
frame.grid(row=0,column=0,sticky="ns")
texteditor.grid(row=0,column=1,sticky="nsew")

window.mainloop()