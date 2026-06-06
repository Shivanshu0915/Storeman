from tkinter import *
from time import sleep
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import login

def load():
       root=Tk() ; root.title("🍳 PLEASE WAIT...")
       root.configure(bg="black") ; root.geometry("650x340+400+200")
       root.maxsize(650,340) ; root.minsize(650,340) ; root.focus_force()
       Label(root,text="Loading...",font="Bahnshrift 18",bg="black",fg="#FFBD09").place(x=121,y=115)

       for i in range(0,40,2):
              Label(root,bg="#1F2732",width=2,height=1).place(x=(i+11)*11,y=150)
       def play():
              for i in range(200):
                     for i in range(1):
                            for j in range(0,40,2):
                                   L=["Initialising..."," ","Initialising..."," "," "*50," ","Be prepared..."," ","Be prepared..."," "," "*50,
                                   " ","Getting Ready..."," ","Getting Ready..."," "," "*50," ","Please wait..."," ","Please wait..."," "," "*50,
                                   " ","Processing..."," ","Processing..."," "," "*50," ","Some more time..."," ","Some more time..."," "," "*50,
                                   " ","Here we go..."," ","Here we go..."]
                                   Label(root,bg="#FFBD09",width=2,height=1).place(x=(j+11)*11,y=150)
                                   Label(root,text=L[j],font="Bahnshrift 10",bg="black",fg="#FFBD09").place(x=161,y=190)
                                   sleep(0.3)
                                   root.update_idletasks()
                                   Label(root,bg="#1F2732",width=2,height=1).place(x=(j+11)*11,y=150)
                     else:
                            root.destroy() ; login.mainwin() 
                
       root.update() ; play()
       root.mainloop()
