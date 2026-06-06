from tkinter import *
from tkinter import messagebox
from PIL import ImageTk, Image
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import login, loading, mysql.connector, decide
from config import asset, DB_HOST, DB_USER, DB_PASS, DB_NAME

val=''
def trans_val():
       return val
       
def reg():
       root=Tk() ; root.title("🖌 REGISTER..") ; root.geometry("1536x800+0+0")
       root.maxsize(1536,800) ; root.minsize(1536,800) ; root.focus_force()

       img = Image.open(asset("reg.jpg")).resize((1532,798),Image.LANCZOS)
       photo = ImageTk.PhotoImage(img)
       Label(root,image=photo,borderwidth='2',bg='blue').place(x=0,y=0,width=1536,height=800)

       frlog=Frame(root,bg="light gray",border=2,relief="solid",height=560,width=460).place(x=210,y=100)
       title=Label(frlog,text="Register Here",font=("stencil",25,"bold"),bg="light gray",fg="#d77337").place(x=295,y=117)

       user=Label(frlog,text="Username",font=("Goudy old style",18,"bold"),bg="light gray",fg="gray").place(x=245,y=195)
       var1=StringVar() ; e1=Entry(frlog,textvariable=var1,width=34,font=1,border=0,bg="light gray").place(x=247,y=230)
       f1=Frame(root,width=380,height=2,bg="#141414").place(x=247,y=256)

       passwd=Label(frlog,text="Password",font=("Goudy old style",18,"bold"),bg="light gray",fg="gray").place(x=245,y=275)
       var2=StringVar() ; e2=Entry(frlog,textvariable=var2,width=32,show='*',font=1,border=0,bg="light gray").place(x=247,y=310)
       f2=Frame(root,width=380,height=2,bg="#141414").place(x=247,y=336)

       add=Label(frlog,text="Email",font=("Goudy old style",18,"bold"),bg="light gray",fg="gray").place(x=245,y=355)
       var3=StringVar() ; e3=Entry(frlog,textvariable=var3,width=32,font=1,border=0,bg="light gray").place(x=247,y=390)
       f3=Frame(root,width=380,height=2,bg="#141414").place(x=247,y=416)

       mbno=Label(frlog,text="Mobile No.",font=("Goudy old style",18,"bold"),bg="light gray",fg="gray").place(x=245,y=435)
       var4=StringVar() ; e4=Entry(frlog,textvariable=var4,width=32,font=1,border=0,bg="light gray").place(x=247,y=470)
       f4=Frame(root,width=380,height=2,bg="#141414").place(x=247,y=496)

       def bk():
              root.destroy() ; decide.dec()
       bkimg = Image.open(asset("bkbtn2.jpg")).resize((70,40),Image.LANCZOS)
       bkphoto = ImageTk.PhotoImage(bkimg)
       bkbtn=Button(root,image=bkphoto,command=bk,font=("Times New Roman",18,"bold"),cursor="hand2")
       bkbtn.place(x=5,y=5,width=70,height=40)

#data base: ===================================================================================================================
       
       db = mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS)
       c = db.cursor()
       c.execute("Show databases")
       for i in c:
              if i == ('project',):
                     break
       else:
              c.execute("create database project")
       
# creating tables: =====================================================================================================
       table_list=[]

       db = mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
       c = db.cursor()
       c.execute("Show tables")
       for i in c:
              table_list.append(i)
       
       if ("customer_data",) not in table_list:
              c.execute("create table customer_data (ID int primary key auto_increment,NAME varchar(50),PASSWORD varchar(50),EMAIL varchar(50),MOBILE_NO varchar(10))")
       if ("purchase_data",) not in table_list:
              c.execute("create table purchase_data (ID bigint primary key auto_increment,NAME varchar(50),MOBILE_NO bigint,PURCHASE varchar(50),REVIEW varchar(50))")
       
# database func : =====================================================================================================
       
       def proceed():
              a=var1.get() ; b=var2.get() ; c=var3.get() ; d=var4.get()
              if a=="" or b=="" or c=="" or d=="":
                     messagebox.showwarning("Error","Either any entry field is empty or not a valid entry")

              elif len(var4.get())!=10:
                     messagebox.showerror("Error","Mobile number not valid !")

              else:
                     global val
                     val=d
                     messagebox.showinfo("Info","Rgistration Completed!")
                     db=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
                     mysqlcursor=db.cursor()
                     mysqlcursor.execute("INSERT INTO CUSTOMER_DATA (NAME,PASSWORD,EMAIL,MOBILE_NO) VALUES (%s,%s,%s,%s)",(a,b,c,d))
                     db.commit() ; root.destroy() ; loading.load()
       def des():
              root.destroy() ; login.enter()

       loginbtn=Button(root,text="Already account?   Login here",border=0,fg='#d77337',bg='light gray',font=("Times New Roman",16,"bold"),command=des,activebackground="light gray",activeforeground="blue",cursor="hand2").place(x=270,y=540,width=280,height=45)
       regbtn=Button(root,text="Sign up",border=2,bg='#d77337',fg='white',font=("Times New Roman",16,"bold"),command=proceed,activebackground="#d77337",activeforeground="white",cursor="hand2").place(x=360,y=635,width=150,height=50)
       root.mainloop()
