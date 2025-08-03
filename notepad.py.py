from tkinter import *
import tkinter.messagebox as ms
from tkinter.filedialog import askopenfilename,asksaveasfilename
import os


root=Tk()
root.geometry("1100x550")
root.title("Unknown-Notepad")
# icon=PhotoImage(file="notepad.png")
# root.iconphoto(False,icon)

#Creat function
def nfile():
    global file
    root.title("Untiteld-Notepad")
    file=None
    textArea.delete(1.0,END)
    
def opfile():
    file=askopenfilename(defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
    if file=="":
        file=None
    else:
        root.title(os.path.basename(file)+"-Notepad")
        textArea.delete(1.0,END)
        f=open(file,'r')
        textArea.insert(1.0,f.read())
        f.close()

def savefile():
    global file
    if file==None:
        file=asksaveasfilename(initialfile="Untiteled.txt",defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
        if file=="":
            file=None
        else:
            f=open(file,'w')
            f.write(textArea.get(1.0,END))
            f.close()
            root.title(os.path.basename(file)+"-Notepad")
    else:
        f=open(file,'w')
        f.write(textArea.get(1.0,END))
        f.close()

def qexit():
    root.destroy()

def tcuting():
    textArea.event_generate("<<Cut>>")

def tcoping():
    textArea.event_generate("<<Copy>>")

def tpasting():
    textArea.event_generate("<<Past>>")

def kbhelp():
    ms.showinfo("About","This GUI is made by K.B Hazra.")

def kburl():
    ms.showwarning("Error..!","www.KBhazra.com")

#scoroll barr
scbar=Scrollbar(root)
scbar.pack(side=RIGHT,fill=Y)

#text bar
textArea=Text(root,font="LucidaConsole 10",yscrollcommand=scbar)
file=None
textArea.pack(expand=True,fill=BOTH)
scbar.config(command=textArea.yview)

#Creat menu bar
mainmenu=Menu(root)
m1=Menu(mainmenu,tearoff=0)
m1.add_command(label="New File...            Ctrl+n",command=nfile)
m1.add_command(label="Open                    Ctrl+o",command=opfile)
m1.add_separator()
m1.add_command(label="Save                      Ctrl+s",command=savefile)
m1.add_command(label="Save As                Ctrl+Shift+x",command=savefile)
m1.add_separator()
m1.add_command(label="Close tab             Ctrl+w",command=quit)
m1.add_command(label="Exit",command=qexit)
mainmenu.add_cascade(label="File",menu=m1)

m2=Menu(mainmenu,tearoff=0)
m2.add_command(label="Cut             Ctrl+x",command=tcuting)
m2.add_command(label="Copy          Ctrl+c",command=tcoping)
m2.add_command(label="Past            Ctrl+v",command=tpasting)
mainmenu.add_cascade(label="Edit",menu=m2)

m3=Menu(mainmenu,tearoff=0)
m3.add_command(label="About            Ctrl+a",command=kbhelp)
m3.add_command(label="Url                  Ctrl+u",command=kburl)
mainmenu.add_cascade(label="Help",menu=m3)
root.config(menu=mainmenu)

root.mainloop()