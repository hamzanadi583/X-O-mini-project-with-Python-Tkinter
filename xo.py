from tkinter import*
from tkinter import messagebox

w = Tk()
w.title("XO game")
w.geometry("500x550")
w.resizable(True,True)

cpt = 0
click = True
def play(x,y,i,j) :
    global click
    global cpt
    if btns[i][j]["text"] =="" :
            btns[i][j].config(text=x if click else y)
            cpt +=1
            click = not click
        
    if verification() == False :
        if cpt < 9 :
             pass
        elif cpt == 9 and winner() == False:
            messagebox.showinfo("Try again","التعادل امعلم")
            delete()
            cpt = 0
        elif cpt == 9 and winner() == True:
            if click == False :
             win = "Player 1 --X"
            else :
                 win = "Player 2 --O"
            messagebox.showinfo("Victory",f"The winner is : {win}")
            delete()
            cpt = 0

    if cpt == 9 and verification()==True and winner() == True :
        if click == False :
             win = "Player 1 --X"
        else :
             win = "Player 2 --O"
        messagebox.showinfo("Victory",f"The winner is : {win}")
        delete()
        cpt = 0

    elif verification()==True and winner() == True :            
        if click == False :
             win = "Player 1 --X"
        else :
             win = "Player 2 --O"
        messagebox.showinfo("Victory",f"The winner is : {win}")
        delete()
        cpt = 0
    

def winner() :
    global win 
    for i in range(3) :
        if btns[i][0]["text"] == btns[i][1]["text"] == btns[i][2]["text"] !="" :
            win = click
            btns[i][0].config(bg="aqua")
            btns[i][1].config(bg="aqua")
            btns[i][2].config(bg="aqua")
            return True
        if btns[0][i]["text"] == btns[1][i]["text"] == btns[2][i]["text"] !="" :
            win = click
            btns[0][i].config(bg="aqua")
            btns[1][i].config(bg="aqua")
            btns[2][i].config(bg="aqua")
            return True
    if btns[0][0]["text"] == btns[1][1]["text"] == btns[2][2]["text"] !="" :
        win = click
        btns[0][0].config(bg='lightgreen')
        btns[1][1].config(bg='lightgreen')
        btns[2][2].config(bg='lightgreen')
        return True
    if btns[0][2]["text"] == btns[1][1]["text"] == btns[2][0]["text"] !="" :
        win = click
        btns[0][2].config(bg='lightgreen')
        btns[1][1].config(bg='lightgreen')
        btns[2][0].config(bg='lightgreen')
        return True
    return False

def verification() :
     if winner() == False or cpt == 9 :
         return False
     else :
         return True
     
def delete() :
    for i in range(3):
        for j in range(3):
           btns[i][j].config(text='',bg="lightgrey")
  
        
label = Label(w,text="X-O   Game",font=("Georgia",20),fg="red")
label.grid(row=0,column=1)

btns=[]
for i in range(3):
    r = []
    for j in range(3):
        btn = Button(w,text="",font=(28),width="16",height="7",bg="lightgrey",command=lambda i=i,j=j:play("X","O",i,j))
        btn.grid(row=1+i,column=j,padx=1,pady=1)
        r.append(btn)
    btns.append(r)


    
w.mainloop()