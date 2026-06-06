from tkinter import *
from tkinter import ttk, messagebox
from PIL import ImageTk,Image
from time import strftime
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mysql.connector, random, loading, decide, register, tempfile, os
import tkinter as tk
from config import asset, DB_HOST, DB_USER, DB_PASS, DB_NAME, ADMIN_USER, ADMIN_PASS

#================= LOGIN AREA ====================================================================================
log_way=0
log_name=''
log_pass=''

def enter():
    root=Tk() ; root.title("⚙ LOGIN AREA...") ; root.geometry("1536x800+0+0")
    root.maxsize(1536,800) ; root.minsize(1536,800) ; root.focus_force()

    def log():
        l=[] ; mydb=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
        c=mydb.cursor() ; c.execute("select name,password from customer_data")
        for i in c:
            l.append(i)
        a=var1.get() ; b=var2.get() ; cl=(a,b)
        global guser,gpass
        guser=a ; gpass=b
        if cl in l:
            global log_way,log_name,log_pass
            log_way=1 ; log_name=a ; log_pass=b

            messagebox.showinfo("Info","Login successful")
            root.destroy() ; loading.load()

        elif var1.get()==ADMIN_USER and var2.get()==ADMIN_PASS:
            messagebox.showinfo("Info","Login successful")
            root.destroy() ; mainwin()

        else:messagebox.showwarning("Error","Either any entry field is empty or not a valid entry")
        
    img = Image.open(asset("reg6.jpeg")).resize((1536,800),Image.LANCZOS)
    photo = ImageTk.PhotoImage(img)
    Label(root,image=photo,borderwidth='2',bg='black').place(x=0,y=0,width=1536,height=800)

    fr=Frame(root,bg="light gray",border=2,relief="solid",height=370,width=520).place(x=420,y=230)
    title=Label(fr,text="Login Here",font=("stencil",27,"bold"),bg="light gray",fg="#d77337").place(x=550,y=245)
    
    user=Label(fr,text="Username",font=("Goudy old style",20,"bold"),bg="light gray",fg="gray").place(x=460,y=325)
    var1=StringVar() ; e1=Entry(fr,textvariable=var1,width=37,font=2,border=0,bg="light gray").place(x=467,y=365)
    f1=Frame(root,width=410,height=2,bg="#141414").place(x=467,y=391)

    passwd=Label(fr,text="Password",font=("Goudy old style",20,"bold"),bg="light gray",fg="gray").place(x=460,y=422)
    var2=StringVar() ; e2=Entry(fr,textvariable=var2,show='*',width=37,font=2,border=0,bg="light gray").place(x=467,y=462)
    f2=Frame(root,width=410,height=2,bg="#141414").place(x=467,y=488)

    logbtn=Button(root,text="Login",border=2,bg='#d77337',fg='white',font=("Times New Roman",18,"bold"),command=log,cursor="hand2",activebackground="#d77337",activeforeground="white")
    logbtn.place(x=590,y=575,width=150,height=50)

    def bk():
        root.destroy() ; decide.dec()
    bkimg = Image.open(asset("bkbtn2.jpg")).resize((70,40),Image.LANCZOS)
    bkphoto = ImageTk.PhotoImage(bkimg)
    bkbtn=Button(root,image=bkphoto,font=("Times New Roman",18,"bold"),command=bk,cursor="hand2")
    bkbtn.place(x=5,y=5,width=70,height=40)

    root.mainloop()

#==================== MAIN ===================================================================================================

revvar="No review"
guser="" ; gpass=""

def mainwin():
    root=Tk() ;  root.title("🛒 DEPARTMENTAL STORE...")
    root.geometry("1536x800+0+0") ; root.focus_force()
    root.maxsize(1536,800) ; root.minsize(1536,800)

#images---------------------------------------------------------------------------
    img1 = Image.open(asset("main4.jpg")).resize((509,134),Image.LANCZOS)
    photo1 = ImageTk.PhotoImage(img1)
    Label(root,image=photo1,borderwidth='2',bg='black').place(x=0,y=0,width=510,height=134)

    img2 = Image.open(asset("main5.jpg")).resize((509,134),Image.LANCZOS)
    photo2 = ImageTk.PhotoImage(img2)
    Label(root,image=photo2,borderwidth='2',bg='black').place(x=510,y=0,width=510,height=134)

    img3 = Image.open(asset("main7.jpg")).resize((509,134),Image.LANCZOS)
    photo3 = ImageTk.PhotoImage(img3)
    Label(root,image=photo3,borderwidth='2',bg='black').place(x=1020,y=0,width=508,height=134)

#clock ---------------------------------------------------------------------------------------------------
    ttl=Label(root,text="ELYSM  DEPARTMENTAL  STORE",font=("times new roman",25,"bold"),fg="red")
    ttl.place(x=0,y=134,width=1536,height=35)

    f1=Frame(root,border=5,relief=GROOVE,bg="white")
    f1.place(x=0,y=170,width=1530,height=625)

    lbltm=Label(ttl,font=("times new roman",14,"bold"),fg="blue")
    lbltm.place(x=0,y=0,width=300,height=30)
    def clk():
        s=strftime("%I:%M:%S %p   %A , %x")
        lbltm.config(text=s)
        lbltm.after(1000, clk)
    clk()

#-lists-----------------------------------------------------------------------------------------------

    list1=["Grocery","Clothes","Cosmetics","Fast food and drinks"]
    glist=[] ; gprice=[] ; gstock=[]
    clist=[] ; cprice=[] ; cstock=[]
    colist=[] ; coprice=[] ; costock=[]
    fdlist=[] ; fdprice=[] ; fdstock=[]
    
#sql-----------------------------------------------------------------------------------------
    def fetch(x,y,z):
        mydb=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
        c=mydb.cursor()
        c.execute("select "+x+" from "+z)
        for i in c:
            for j in i:
                y.append(j)
        mydb.commit()
    
    fetch("product_name",glist,"grocery") ; fetch("price",gprice,"grocery")
    fetch("product_name",clist,"clothes") ; fetch("price",cprice,"clothes")
    fetch("product_name",colist,"cosmetics") ; fetch("price",coprice,"cosmetics")
    fetch("product_name",fdlist,"drinks") ; fetch("price",fdprice,"drinks")
    list2=[glist,clist,colist,fdlist] ; list3=[gprice,cprice,coprice,fdprice]

#sql for saving data---------------------------------------------------------------------------------------
    def svdata():
        global revvar
        revvar="No review"
        s="INSERT INTO PURCHASE_DATA (NAME,MOBILE_NO,PURCHASE,REVIEW) VALUES(%s,%s,%s,%s)"
        t=(evar2.get(),evar1.get(),svar3.get(),revvar)
        db=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
        ce=db.cursor() ; ce.execute(s,t)
        db.commit()

#connecting-------------------------------------------------------------------------------------------------
    def category(event=""):
        for i in range(0,len(list1)):
            if ce1.get()==list1[i]:
                ce2.config(value=list2[i])
                ce2.current(0)
    
    def quan():
        a=ce1.get() ; b=ce2.get()
        if a=="Fast food and drinks":
            a="Drinks"
        db=mysql.connector.connect(user=DB_USER,host=DB_HOST,passwd=DB_PASS,database=DB_NAME)
        c=db.cursor()
        c.execute("select quantity from "+a+" where product_name="+"'"+b+"'")
        for i in c:
            l8=Label(pf,text="In Stock : "+str(i[0]),font=("arial",11,"bold"),bg="lightblue",fg="blue",width=15,height=1)
            l8.grid(row=1,column=3,padx=10,pady=4,stick=W)
            
    def prc(event=""):
        a=ce2.get()
        for i in range(0,len(list1)):
            if a in (list2[i]):
                b=list2[i].index(a)
                ce3.config(value=list3[i][b])
                ce3.current(0)
                cevar4.set(1)
                quan()
               
#customer frame --------------------------------------------------------------------------------------------------
    cf=LabelFrame(f1,text="Customer",font=("times new roman",14,"bold"),fg="red",bg="white")
    cf.place(x=10,y=5,width=350,height=140)

    evar1=StringVar()
    l1=Label(cf,text="Mobile no.",font=("arial",11,"bold"),bg="white")
    l1.grid(row=0,column=0,padx=5,pady=4,stick=W)
    e1=ttk.Entry(cf,textvariable=evar1,width=26,font=("arial",10,"bold"))
    e1.grid(row=0,column=1,pady=4,padx=4)

    evar2=StringVar()
    l2=Label(cf,text="Customer Name",font=("arial",11,"bold"),bg="white")
    l2.grid(row=1,column=0,padx=5,pady=4,stick=W)
    e2=ttk.Entry(cf,textvariable=evar2,width=26,font=("arial",10,"bold"))
    e2.grid(row=1,column=1,pady=4,padx=4)

    evar3=StringVar()
    l3=Label(cf,text="Email",font=("arial",11,"bold"),bg="white")
    l3.grid(row=2,column=0,padx=5,pady=4,stick=W)
    e3=ttk.Entry(cf,textvariable=evar3,width=26,font=("arial",10,"bold"))
    e3.grid(row=2,column=1,pady=4,padx=4)

# assigning customer's data -----------------------------------------------------------------
    if log_way==0:
        mob=register.trans_val()
        
        db = mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
        c = db.cursor()
        c.execute("select name,email,mobile_no from customer_data where mobile_no="+"'"+mob+"'")
        for i in c:
            evar1.set(i[2]) ; evar2.set(i[0]) ; evar3.set(i[1])

        e1.config(state="readonly") ; e2.config(state="readonly") ; e3.config(state="readonly")
    
    elif log_way==1:
        a=log_name ; b=log_pass
        db = mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
        c = db.cursor()
        c.execute("select name,email,mobile_no from customer_data where name="+"'"+a+"'"+" and password="+"'"+b+"'")
        for i in c:
            evar1.set(i[2]) ; evar2.set(i[0]) ; evar3.set(i[1])

        e1.config(state="readonly") ; e2.config(state="readonly") ; e3.config(state="readonly")

#product ------------------------------------------------------------------

    pf=LabelFrame(f1,text="Product",font=("times new roman",14,"bold"),fg="red",bg="white")
    pf.place(x=370,y=5,width=620,height=140)

    l4=Label(pf,text="Select Category",font=("arial",11,"bold"),bg="white")
    l4.grid(row=0,column=0,padx=5,pady=4,stick=W)
    ce1=ttk.Combobox(pf,font=("arial",10,"bold"),value=list1,width=24,state="readonly")
    ce1.current(0)
    ce1.grid(row=0,column=1,pady=2,padx=5)
    ce1.bind("<<ComboboxSelected>>",category)

    cevar2=StringVar()
    l5=Label(pf,text="Product Name",font=("arial",11,"bold"),bg="white")
    l5.grid(row=1,column=0,padx=5,pady=4,stick=W)
    ce2=ttk.Combobox(pf,textvariable=cevar2,font=("arial",10,"bold"),width=24,state="readonly")
    ce2.grid(row=1,column=1,pady=2,padx=5)
    ce2.bind("<<ComboboxSelected>>",prc)

    cevar3=IntVar()
    l6=Label(pf,text="Price",font=("arial",11,"bold"),bg="white")
    l6.grid(row=2,column=0,padx=5,pady=4,stick=W)
    ce3=ttk.Combobox(pf,textvariable=cevar3,font=("arial",10,"bold"),width=24,state="readonly")
    ce3.grid(row=2,column=1,pady=2,padx=5)

    cevar4=IntVar()
    l7=Label(pf,text="Quantity",font=("arial",11,"bold"),bg="white")
    l7.grid(row=0,column=2,padx=5,pady=4,stick=W)
    ce4=ttk.Entry(pf,textvariable=cevar4,width=24,font=("arial",10,"bold"))
    ce4.grid(row=0,column=3,pady=2,padx=5)

#bill area -------------------------------------------------------------------------------------------------------

    billnum=StringVar()
    rn=random.randint(1000,9999)

# bill no check in database : -------------------------------------------------------------------------------------
    '''
    db = mysql.connector.connect(host="localhost",user="root",passwd="")
    c = db.cursor()
    c.execute("Select * from purchase_data;")
    for i in c:
        if i == ('bookshop',):
            break
    else:
        c.execute("create database bookshop")'''
#-------------------------------------------------------------------------------------------------------------------

    billnum.set(rn)

    bf=LabelFrame(f1,text="Bill Area",font=("times new roman",14,"bold"),fg="red",bg="white")
    bf.place(x=1005,y=5,width=480,height=480)

    scroll_y=Scrollbar(bf,orient=VERTICAL)
    ta=Text(bf,yscrollcommand=scroll_y.set,bg="white",fg="blue",font=("times new roman",14,"bold"))

    scroll_y.pack(side=RIGHT,fill=Y)
    scroll_y.config(command=ta.yview)
    ta.pack(fill=BOTH,expand=1)

#bill working---------------------------------------------------------------------------------------
    def welcome():
        ta.delete(1.0,END)
        ta.insert(END,"\tWelcome To Elysm Departmental Store\n\n")
        ta.insert(END,f" Bill Number : {billnum.get()}\n")
        ta.insert(END,f" Customer Name : {evar2.get()}\n")
        ta.insert(END,f" Phone number : {evar1.get()}\n")
        ta.insert(END,f" Customer Email : {evar3.get()}\n")

        ta.insert(END,"="*40+"\n")
        ta.insert(END,f" Products\t\t\t Qty\t Price\n")
        ta.insert(END,"="*40+"\n")
    welcome()

#Bottom button functions -----------------------------------------------------------------------------------------------------

    totlst=[]
    chngcat=[] ; chngnm=[] ; chngstk=[]
    prb=[]
    def changestk():
        for i in chngnm:
            ind=chngnm.index(i)
            if chngcat[ind]=="Fast food and drinks":
                chngcat[ind]="Drinks"

            db=mysql.connector.connect(user=DB_USER,host=DB_HOST,password=DB_PASS,database=DB_NAME)
            c=db.cursor()
            c.execute("update "+chngcat[ind]+" set quantity=quantity-"+str(chngstk[ind])+" where product_name="+"'"+str(i)+"'")
            db.commit()

    def atc():
        p=(cevar3.get())*(cevar4.get())
        totlst.append(p)

        if evar1.get()=="" or evar2.get()=="" or evar3.get()=="":
            messagebox.showerror("Error","Please enter your details in each field given in cutomer section.")
            cevar2.set("") ; cevar3.set(0) ; cevar4.set(0)
            svar1.set("") ; svar2.set("") ; svar3.set("")
            totlst.clear()
        elif cevar2.get()=="" or cevar3.get()==0:
            messagebox.showerror("Error","Please select any product.")
            svar1.set("") ; svar2.set("") ; svar3.set("")
            totlst.clear()
        else:
            ta.insert(END,f" {cevar2.get()}\t\t\t  {cevar4.get()}\t {p}\n ")
            gs=(sum(totlst)*8)/100
            svar1.set(str('Rs.%.2f'%(sum(totlst))))
            svar2.set(str('Rs.%.2f'%(gs)))
            svar3.set(str('Rs.%.2f'%((sum(totlst) + gs ))))
            st1.config(state="readonly") ; st2.config(state="readonly") ; st3.config(state="readonly")

            chngcat.append(ce1.get()) ; chngnm.append(cevar2.get()) ; chngstk.append(cevar4.get())

    def genbill():
        if evar1.get()=="" or evar2.get()=="" or evar3.get()=="":
            messagebox.showerror("Error","Please enter your details in each field given in cutomer section.")
        elif cevar2.get()=="" or cevar3.get()==0:
            messagebox.showerror("Error","Please select any product.")
        else:
            data=ta.get(10.0,(10.0+float(len(totlst))))
            welcome()
            ta.insert(END,data)
            ta.insert(END,"\n"+"="*40)
            ta.insert(END,f"\n Sub Amount :\t\t\t {svar1.get()}")
            ta.insert(END,f"\n GST Amount :\t\t\t {svar2.get()}")
            ta.insert(END,f"\n Total Amount :\t\t\t {svar3.get()}")
            ta.insert(END,"\n"+"="*40)
            svdata()
            messagebox.showinfo("Info","Thanks "+evar2.get()+" for shopping on Elysm Departmental Store."+"\n"+"😊Don't forget to leave your precious review.😊")
            changestk() ; prb.append(1)

    def clr():
        ta.delete(1.0,END)
        evar1.set("") ;  evar2.set("") ; evar3.set("")
        z=random.randint(1000,9999) ; billnum.set(z)
        ce1.current(0) ; cevar2.set("") ; cevar3.set(0) ; cevar4.set(0) ; totlst.clear()
        svar1.set("") ; svar2.set("") ; svar3.set("")
        l8=Label(pf,text="",font=("arial",11,"bold"),bg="white",fg="blue",width=15,height=1)
        l8.grid(row=1,column=3,padx=10,pady=4,stick=W)
        welcome()
        chngcat.clear() ; chngnm.clear() ; chngstk.clear()

    def rev():
        a=evar1.get() ; b=evar2.get() ; c=evar3.get()
        if a=='' and b=='' and c=='':
            messagebox.showerror("Error","Please fill required details first.")
        else:
            trylst=[]
            db=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
            c=db.cursor()
            c.execute("select name,mobile_no from purchase_data")
            
            for i in c:
                trylst.append(i)
            cdt=[str(b),int(a)] ; dta=tuple(cdt)

            if dta in trylst:
                def dn():
                    global revvar
                    revvar=rta.get(1.0,END)
                    db=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
                    c=db.cursor()
                    c.execute("update purchase_data set review="+"'"+revvar+"'"+" where name="+"'"+b+"'")
                    db.commit()
                    messagebox.showinfo("Info","Review added succesfully.")
                    r.destroy()

                r=Tk()
                r.geometry("300x150+650+300") ; r.title("Review")
                r.config(bg="cyan") ; r.maxsize(300,150) ; r.minsize(300,150)
                rlb=Label(r,text="Enter your review here in less than \n 50 characters.",font=("arial",11,"bold"),fg="blue",bg="cyan")
                rlb.place(x=15,y=10)
                rta=Text(r,bg="white",fg="blue",font=("arial",12),width=28,height=2,bd=2,relief=GROOVE)
                rta.place(x=20,y=65)
                Button(r,text="Done",command=dn,width=6,bd=3,relief=GROOVE).place(x=220,y=115)
                r.mainloop()
            else:
                messagebox.showerror("Error","You haven't made any purchase.. so make any purchase first in order to review")

    def go():
        root.destroy()
    
    def prnt():
        if 1 in prb:
            a=ta.get(1.0,END)
            f1=tempfile.mktemp(".txt")
            open(f1,"w").write(a)
            os.startfile(f1,"print")
        else:
            messagebox.showerror("Error","Make any purchase first..")

#sub total--------------------------------------------------------------------------------------------
    finalf=LabelFrame(f1,text="Bill Counter",font=("times new roman",14,"bold"),fg="red",bg="white")
    finalf.place(x=0,y=485,width=1520,height=125)

    svar1=StringVar()
    slb1=Label(finalf,text="Sub Total",font=("arial",11,"bold"),bg="white")
    slb1.grid(row=0,column=0,padx=5,pady=4,stick=W)
    st1=ttk.Entry(finalf,textvariable=svar1,width=24,font=("arial",10,"bold"))
    st1.grid(row=0,column=1,pady=2,padx=5)

    svar2=StringVar()
    slb2=Label(finalf,text="GST",font=("arial",11,"bold"),bg="white")
    slb2.grid(row=1,column=0,padx=5,pady=4,stick=W)
    st2=ttk.Entry(finalf,textvariable=svar2,width=24,font=("arial",10,"bold"))
    st2.grid(row=1,column=1,pady=2,padx=5)

    svar3=StringVar()
    slb3=Label(finalf,text="Total",font=("arial",11,"bold"),bg="white")
    slb3.grid(row=2,column=0,padx=5,pady=4,stick=W)
    st3=ttk.Entry(finalf,textvariable=svar3,width=24,font=("arial",10,"bold"))
    st3.grid(row=2,column=1,pady=2,padx=5)

    btnfr=Frame(finalf,bd=2,bg="white")
    btnfr.place(x=320,y=0)

    bprnt=Button(btnfr,text="Add To Cart",command=atc,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    bprnt.grid(row=0,column=1,padx=3)

    b1=Button(btnfr,text="Generate Bill",command=genbill,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    b1.grid(row=0,column=2,padx=3)
    
    b2=Button(btnfr,text="Print Bill",command=prnt,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    b2.grid(row=0,column=3,padx=3)
    
    b3=Button(btnfr,text="Review",command=rev,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    b3.grid(row=0,column=4,padx=3)

    b4=Button(btnfr,text="Clear",command=clr,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    b4.grid(row=0,column=5,padx=3)

    b5=Button(btnfr,text="Exit",command=go,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    b5.grid(row=0,column=6,padx=3)

#middle images frame--------------------------------------------------------------------------------------------------------------

    imgfr=Frame(f1,bg="white")
    imgfr.place(x=10,y=150,width=980,height=340)

    img4 = Image.open(asset("main3.jpg")).resize((488,340),Image.LANCZOS)
    photo4 = ImageTk.PhotoImage(img4)
    Label(imgfr,image=photo4,bd=2,bg="black").place(x=0,y=2,width=490,height=333)

    img5 = Image.open(asset("main1.jpg")).resize((488,340),Image.LANCZOS)
    photo5 = ImageTk.PhotoImage(img5)
    Label(imgfr,image=photo5,bd=2,bg="black").place(x=490,y=2,width=490,height=333) 

#============================ ADMIN ============================================================================================

    def f1forg():
        f1.place_forget()
    def f1plc():
        f1.place(x=0,y=170,width=1530,height=625)
    def newforg():
        nf1.place_forget()
    def newplc():
        nf1.place(x=0,y=170,width=1530,height=625)

#===== FRAMES ================================================================================================================
    nf1=Frame(root,border=5,relief=GROOVE,bg="white")
    nf1.place(x=0,y=170,width=1530,height=625)

    btfr=LabelFrame(nf1,text=" Changes with data ",font=("times new roman",14,"bold"),fg="red",bg="white",labelanchor="n")
    btfr.place(x=1020,y=5,width=480,height=480)

    adimg6 = Image.open(asset("main1.jpg")).resize((1530,625),Image.LANCZOS)
    adphoto6 = ImageTk.PhotoImage(adimg6)
    Label(btfr,image=adphoto6,bd=2,bg="black").place(x=0,y=0,width=1530,height=625)

    adbtns=LabelFrame(nf1,text="Buttons",font=("times new roman",14,"bold"),fg="red",bg="white")
    adbtns.place(x=0,y=485,width=1520,height=125)
    Label(adbtns,image=adphoto6,bd=2,bg="black").place(x=0,y=0,width=1530,height=625)

#=============== Treeview defintion ===================================================================================

    mydb=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
    c=mydb.cursor()
    c.execute("select * from purchase_data")

    s=ttk.Style() ; s.theme_use("clam")

    s.configure("Treeview.Heading",foreground="#662d0d",background="silver",font=("verdana",11,"bold"))
    s.configure(".",font=("Calibri",11))
    s.configure("Treeview", background="#f6cc75",foreground="black",fieldbackground="#f6cc75",rowheight=25)
    s.map("Treeview",background=[("selected","#3c5dbd")])
    
    purdat=["ID","NAME","MOBILE","BILL","REVIEW"]
    itms=["ID","PRODUCT NAME","PRICE","QUANTITY"]
    adcstdt=["ID","NAME","PASSWORD","EMAIL","MOBILE NO"]
    itmwd=[100,250,200,200] ; dtwd=[100,270,200,200,300] ; adcustwd=[100,270,200,250,200]

    def treetbl(x,y,z,cv):
        tbfr=Frame(nf1,border=0)
        tbfr.place(x=15,y=13,width=980,height=470)

        def addata(e):
            f=tbl.focus()
            content=(tbl.item(f))
            rec=content["values"]
            advar1.set(cv) ; advar2.set(rec[1]) ; advar3.set(rec[2]) ; advar4.set(rec[3])

        tbl=ttk.Treeview(tbfr,show="headings",columns=tuple(y))
        for i in range(len(y)):
            tbl.column(y[i],width=z[i],minwidth=10,anchor=tk.CENTER)
            tbl.heading(y[i],text=y[i],anchor=tk.CENTER)
        
        mydb=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
        c=mydb.cursor()
        c.execute("select * from "+x)
        if x=="purchase_data" or x=="customer_data":
            count=1
            for i in c:
                tbl.insert('',count,text='',values=(count,i[1],i[2],i[3],i[4]))
                count=count+1
        else:
            count=1
            for i in c:
                tbl.insert('',count,text='',values=(count,i[1],i[2],i[3]))
                count=count+1

        hsb=Scrollbar(tbfr,orient=HORIZONTAL)
        vsb=Scrollbar(tbfr,orient=VERTICAL)

        tbl.config(xscrollcommand=hsb.set)
        tbl.config(yscrollcommand=vsb.set)

        hsb.pack(fill=X,side=BOTTOM)
        hsb.config(command=tbl.xview)
        vsb.pack(fill=Y,side=RIGHT)
        vsb.config(command=tbl.yview)
        tbl.pack(fill=BOTH,expand=1)
        tbl.bind("<ButtonRelease-1>",addata)
        
#============= Changes with data field  =============================================================================

    advar1=StringVar()
    advar2=StringVar()
    advar3=StringVar()
    advar4=StringVar()

    adl1=Label(btfr,text="🛒 Category",font=("arial",15,"bold"),bg="silver",fg="#662d0d",width=10)
    adl1.place(x=50,y=70)
    ade1=ttk.Entry(btfr,textvariable=advar1,width=20,font=("arial",15))
    ade1.place(x=210,y=70)

    adl2=Label(btfr,text="🔍 Product",font=("arial",15,"bold"),bg="silver",fg="#662d0d",width=10)
    adl2.place(x=50,y=120)
    ade2=ttk.Entry(btfr,textvariable=advar2,width=20,font=("arial",15))
    ade2.place(x=210,y=120)

    adl3=Label(btfr,text="💰 Price",font=("arial",15,"bold"),bg="silver",fg="#662d0d",width=10)
    adl3.place(x=50,y=170)
    ade3=ttk.Entry(btfr,textvariable=advar3,width=20,font=("arial",15))
    ade3.place(x=210,y=170)

    adl4=Label(btfr,text="📊 Stock",font=("arial",15,"bold"),bg="silver",fg="#662d0d",width=10)
    adl4.place(x=50,y=220)
    ade4=ttk.Entry(btfr,textvariable=advar4,width=20,font=("arial",15))
    ade4.place(x=210,y=220)

#========= Button functions =====================================================================================

    def adit():
        a=advar2.get() ; b=advar3.get() ; w=advar4.get() ; t=advar1.get()
        if t not in ("Grocery","Clothes","Drinks","Cosmetics"):
            messagebox.showerror("Error","Sorry you cannot make changes to this...")
        else:
            mydb=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
            c=mydb.cursor()
            c.execute("INSERT INTO "+advar1.get()+" (PRODUCT_NAME,PRICE,QUANTITY) VALUES (%s,%s,%s)",(a,b,w))
            mydb.commit()
            messagebox.showinfo("Info","Data added succesfully!")

            if t=="Grocery":
                grcdt()
            elif t=="Clothes":
                clthdt()
            elif t=="Cosmetics":
                cosdt()
            elif t=="Drinks":
                fooddt()
    
    def adupdt():
        t=advar1.get() ; x=advar2.get() ; y=advar3.get() ; z=advar4.get()
        if t not in ("Grocery","Clothes","Drinks","Cosmetics"):
            messagebox.showerror("Error","Sorry you cannot make changes to this...")
        else:
            mydb=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
            c=mydb.cursor()
            c.execute("update "+t+" set price="+y+",quantity="+z+" where product_name="+"'"+x+"'")
            mydb.commit()
            messagebox.showinfo("Info","Data updated succesfully!")

            if t=="Grocery":
                grcdt()
            elif t=="Clothes":
                clthdt()
            elif t=="Cosmetics":
                cosdt()
            elif t=="Drinks":
                fooddt()

    def addelt():
        t=advar1.get() ; x=advar2.get()
        if t not in ("Grocery","Clothes","Drinks","Cosmetics"):
            messagebox.showerror("Error","Sorry you cannot make changes to this...")
        else:
            mydb=mysql.connector.connect(host=DB_HOST,user=DB_USER,passwd=DB_PASS,database=DB_NAME)
            c=mydb.cursor()
            c.execute("delete from "+t+" where product_name="+"'"+x+"'")
            mydb.commit()
            messagebox.showinfo("Info","Data deleted succesfully!")

            if t=="Grocery":
                grcdt()
            elif t=="Clothes":
                clthdt()
            elif t=="Cosmetics":
                cosdt()
            elif t=="Drinks":
                fooddt()

    def saledt():
        treetbl(x="purchase_data",y=purdat,z=dtwd,cv="Purchase_data")

    def grcdt():
        treetbl(x="grocery",y=itms,z=itmwd,cv="Grocery")
    
    def clthdt():
        treetbl(x="clothes",y=itms,z=itmwd,cv="Clothes")

    def cosdt():
        treetbl(x="cosmetics",y=itms,z=itmwd,cv="Cosmetics")
    
    def fooddt():
        treetbl(x="drinks",y=itms,z=itmwd,cv="Drinks")
    
    def custmdt():
        treetbl(x="customer_data",y=adcstdt,z=adcustwd,cv="Customer_data")
    def bk2():
        newforg() ; f1plc()
        
#===========BUTTONS===============================================================================================

    bkbtn1=Button(adbtns,text="Customer area",command=bk2,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    bkbtn1.place(x=90,y=20)

    adb10=Button(adbtns,text="Register Data",command=custmdt,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    adb10.place(x=290,y=20)

    adb1=Button(adbtns,text="Add",command=adit,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    adb1.place(x=490,y=20)
    
    adb2=Button(adbtns,text="Update",command=adupdt,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    adb2.place(x=690,y=20)
    
    adb3=Button(adbtns,text="Delete",command=addelt,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    adb3.place(x=890,y=20)

    adb4=Button(adbtns,text="Sale data",command=saledt,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    adb4.place(x=1090,y=20)

    adb5=Button(adbtns,text="Exit",command=go,height=2,font=("arial",15,"bold"),bg="orangered",fg="white",width=15,cursor="hand2")
    adb5.place(x=1290,y=20)

#===Buttons for items ============================================================================================

    adb6=Button(btfr,text="Grocery",bd=3,relief=RAISED,command=grcdt,font=("arial",12,"bold"),bg="#3c5dbd",fg="white",width=10,cursor="hand2")
    adb6.place(x=110,y=320)

    adb7=Button(btfr,text="Clothes",bd=3,relief=RAISED,command=clthdt,font=("arial",12,"bold"),bg="red",fg="white",width=10,cursor="hand2")
    adb7.place(x=110,y=380)

    adb8=Button(btfr,text="Cosmetics",bd=3,relief=RAISED,command=cosdt,font=("arial",12,"bold"),bg="green",fg="white",width=10,cursor="hand2")
    adb8.place(x=270,y=320)

    adb9=Button(btfr,text="Drinks/Food",bd=3,relief=RAISED,command=fooddt,font=("arial",12,"bold"),bg="#ffb115",fg="white",width=10,cursor="hand2")
    adb9.place(x=270,y=380)

#===FUNCTIONS======================================================================================================
    treetbl(x="grocery",y=itms,z=itmwd,cv="grocery")
    if guser=="elysm" and gpass=="shiva":
        f1forg() ; newplc()
    else:
        newforg() ; f1plc()
    root.mainloop()
