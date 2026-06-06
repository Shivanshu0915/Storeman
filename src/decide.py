from concurrent.futures import thread
from tkinter import *
from PIL import ImageTk,Image
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import register, login
from config import asset
# import pyttsx3,threading

# def bolo():
#        engine=pyttsx3.init()
#        engine.setProperty('rate',150)
#        engine.say("Welcome To Elysm Departmental Store !")
#        engine.runAndWait()

def dec(): 
       root=Tk() ; root.title("🎀 WELCOME...") ; root.geometry("1536x800+0+0")
       root.maxsize(1536,800) ; root.minsize(1536,800) ; root.focus_force()

       img = Image.open(asset("Untitled.jpg")).resize((1536,800),Image.LANCZOS)
       photo = ImageTk.PhotoImage(img)
       Label(root,image=photo,borderwidth='2',bg='black').place(x=0,y=0)

       def customer():
        root.destroy() ; register.reg()
       def admin():
        root.destroy() ; login.enter()

       img1 = Image.open(asset("admin.png")).resize((250,250),Image.LANCZOS)
       photo1 = ImageTk.PhotoImage(img1)
       img2 = Image.open(asset("Customers.png")).resize((250,250),Image.LANCZOS)
       photo2 = ImageTk.PhotoImage(img2)

       b1=Button(root,image=photo1,border=2,relief="groove",bg="gray",fg="white",activebackground="gray",command=admin,cursor="hand2").place(x=410,y=280,width=270,height=250)
       btn1=Button(root,text="Admin",border=2,relief="groove",bg="gray",fg="black",font=("times new roman",25,"bold"),activebackground="gray",command=admin,cursor="hand2").place(x=410,y=530,width=270,height=50)
       b2=Button(root,image=photo2,border=2,relief="groove",bg="gray",fg="white",activebackground="gray",command=customer,cursor="hand2").place(x=770,y=280,width=270,height=250)
       btn2=Button(root,text="Customer",border=2,relief="groove",bg="gray",fg="black",font=("times new roman",25,"bold"),activebackground="gray",command=customer,cursor="hand2").place(x=770,y=530,width=270,height=50)
       root.mainloop()
    
if __name__=="__main__":
       dec()
       '''
       t=threading.Thread(target=dec,args=())
       t2=threading.Thread(target=bolo,args=())
       t.start()
       t2.start()
       '''
