import random
import time
from tkinter import *
import tkinter as tk
def clear(a):
    exp=open(a, mode='a+')
    exp.seek(0)
    exp.truncate()
    exp.seek(0)
    exp.write('0')
    exp.close()
def thefullprogram(): 
    def helpme(): 
        print("\n----------------------------------------------------------------------------------------------\nThis program is a Game of dice.\n The rules are as follows:\n \t- Each player rolls 2 dice each round.\n \t- if your total for that round is even, you shall gain an additional 10 points;\n \t  if your total for that round is odd you shall lose 5 points.\n \t- There are 5 rounds.\n \t- if you roll a double you can roll another die and add that to your current\n \t  score WITHOUT the extra subtract/gain rule present in any way for that round.\n \t- MOST IMPORTANT RULE: have fun :)\nNOTE: Reset scores if stats did not reset.\n----------------------------------------------------------------------------------------------") 
    def fullreset1():
        clear('testfile1.txt')
        clear('scorekeeper1.txt')
        print('PLAYER 1 RESET COMPLETE')
    def fullreset2():
        clear('scorekeeper2.txt')
        clear('testfile2.txt')
        print('PLAYER 2 RESET COMPLETE')
    def ifstatements(a,b): 
        if a==b: 
            tot=a+b+random.randint(1,6) 
            print("You gained an extra roll, nice!\nROLLING IN:")
            z=4
            while z>1:
                z=z-1
                print(str(z),"...")
                time.sleep(1)        
            print("Your extra roll was a: "+str(tot-(a+b))+" \nand therefore your total score at the moment is :"+str(tot))
            return tot 
        if (a+b)%2==1: 
            tot=(a+b)-5 
            print("You had an odd score for this round so... YOU LOSE 5 POINTS :(") 
            return tot 
        if (a+b)%2==0: 
            tot=(a+b)+10 
            print("You had an even score for this round so... YOU GAIN 10 POINTS :)") 
            return tot
    def save(exp,link,p):
        a=[word for word in open(link)]
        tot=int(a[0])+p
        if tot<0:
            tot=0
        s=save1(exp, tot)
        return tot
    def save1(exp, tot):
        exp.seek(0)
        exp.truncate()
        exp.seek(0)
        exp.write(str(tot))
        exp.close()        
    def spin():
        spin1, spin2=random.randint(1,6), random.randint(1,6) 
        print("\n-------------------------------------------------------------\n***********************************************\nYou have rolled: |"+str(spin1)+"| For dice 1 and: |"+str(spin2)+"| For dice 2!\n") 
        out=ifstatements(spin1, spin2) 
        print("Your end score for this round is: "+str(out)+"\n***********************************************")     
        return out
    def rounds(linkc,tot):
        a=[word for word in open(linkc)]
        if int(a[0])>5:
            return int(a[0])
        elif int(a[0])<=5:
            tot=int(a[0])+1
            linkc=open(linkc, mode='a+')
            inc=save1(linkc, tot)
            return tot
    def showleaders():
        array=[line.rstrip().split("¬") for line in open('leaders.txt')]
        print("\n--------------------------------------------------\n!\t|Name|\t   |Date|\t|Score|\t\t!")
        for j in range(len(array)):
            print("!\t "+str(array[j][0])+"\t  "+str(array[j][1])+"\t  "+str(array[j][2]+"\t\t!"))
        print("--------------------------------------------------\n")
    def run(link,exp,r,d):
        if r<6:
            p=spin()
            a=save(exp,link,p)        
            print('It is round: '+str(r)+' for: '+str(d))
            print('\nYour total score, '+str(d)+' at this time is:\t'+str(a)+'\n-------------------------------------------------------------')
        else:
            print('You have reached maximum rounds '+str(d)+' (5).\n Please wait for the other player to finish. ')        
    def select():
        p1round, p1score, p2round, p2score=[word for word in open('scorekeeper1.txt')], [word for word in open('testfile1.txt')], [word for word in open('scorekeeper2.txt')], [word for word in open('testfile2.txt')]
        pones, poner, ptwos, ptwor=int(p1score[0]), int(p1round[0]), int(p2score[0]), int(p2round[0])
        if poner>=5 and ptwor>=5:
            erounds=0
            while pones==ptwos:
                erounds=+1
                print('\n Scores are even. Automatically re-rolling... \n')
                time.sleep(2)
                print("Player 1:")
                pones=pones+spin()
                time.sleep(3)
                print("\nPlayer 2:")
                ptwos=ptwos+spin()
                time.sleep(1)
                print("Player one's score is now: "+str(pones)+" and player two's score is: "+str(ptwos))
            win=max(pones,ptwos)
            if pones<ptwos:
                playerwinname="Player 2"
            elif pones>ptwos:
                playerwinname="Player 1"
            print ("\n================================================================== \n****CONGRATULATIONS,"+str(playerwinname)+"**** YOU HAVE WON!\n - Your final score was: "+str(win)+"\n - There was: "+str(erounds)+" extra rounds\n" " - Thank you for playing.\n - To play again: reset both scores and start rolling!\n - To exit, simply click the red 'exit' button.\n==================================================================")
            array=[line.rstrip().split("¬") for line in open('leaders.txt')]
            for j in range(len(array)):
                if win>int(array[j][2]):
                    print("You are in the top 5!")
                    name=str(input("Enter name here(max 4 characters only please.): "))[:4]
                    date1=str(input("Enter the current day here: "))[:2]
                    date2=str(input("Enter the current month here: "))[:2]
                    date3=str(input("Enter the current year here: "))[:4]
                    array[j][0], array[j][1],  array[j][2]=name, (date1+'/'+date2+'/'+date3), str(win)
                    leaderfile=open('leaders.txt', mode='a+')
                    leaderfile.seek(0)
                    leaderfile.truncate()
                    leaderfile.seek(0)
                    for j in range(len(array)):
                        leaderfile.write('¬'.join(array[j])+'\n')
                    leaderfile.close()
                    print('You are now in the top 5!! well done!')
                    showleaders()
                    return win    
    def roll1():    
        tot, link, exp, linkc, d=0, ('testfile1.txt') , open('testfile1.txt', mode='a+'), ('scorekeeper1.txt'), 'Player 1'      
        r=rounds(linkc,tot)
        run(link,exp,r,d)
        select()
    def roll2():
        tot, p, linkc, link, exp=0, 'Player 2', ('scorekeeper2.txt'), ('testfile2.txt'), open('testfile2.txt', mode='a+')
        r=rounds(linkc,tot)
        run(link,exp,r,p)
        select()      
    window=Tk() 
    window.title("NEA Program Manager") 
    window.geometry("425x225") 
    window.resizable(False, False) 
    window.configure(background="Black") 
    frame_grid = Frame(window)
    frame_grid.grid(row=0, column=0, columnspan=1, padx=30, pady=10) 
                 
    frame_grid2 = Frame(window) 
    frame_grid2.grid(row=0, column=1, columnspan=1, padx=30, pady=10)

    frame_grid3 = Frame(window) 
    frame_grid3.grid(row=4, column=1, columnspan=2, padx=30, pady=10)

    frame_main = Frame(window) 
    frame_main.grid(row=0, column=2, columnspan=2, padx=30, pady=10) 

    frame_main2 = Frame(window) 
    frame_main2.grid(row=2, column=1, columnspan=4, padx=30, pady=10)

    frame_main3 = Frame(window) 
    frame_main3.grid(row=1, column=0, columnspan=1, padx=30, pady=10)

    frame_main5 = Frame(window) 
    frame_main5.grid(row=2, column=0, columnspan=1, padx=30, pady=10)

    frame_main4 = Frame(window) 
    frame_main4.grid(row=1, column=1, columnspan=1, padx=30, pady=10)
 
    task1_button = Button(frame_grid, text="P1 ROLL", font=("Courier", 20, "bold"), command = roll1, bg="Green") 
    task1_button.grid(row=0, column=0, padx=5, pady=5) 

    button = Button(frame_main3, text="P2 ROLL", font=("Courier", 20, "bold"), command = roll2, bg="Dark Blue") 
    button.grid(row=4, column=0, padx=5, pady=5)
   
    helpme = Button(frame_main, text="?", height=0, font=("Courier", 9, "bold"), command = helpme, bg="white") 
    helpme.grid(row=1, column=0, padx=1, pady=1)  

    button = Button(frame_main2, text="Exit", font=("Courier", 8, "bold italic"), command = window.destroy, bg="Red") 
    button.grid(row=3, column=0, padx=5, pady=5)

    button2 = Button(frame_grid2, text="FULL P1 \nSTAT RESET", font=("Courier", 8, "bold italic"), command = fullreset1, bg="purple") 
    button2.grid(row=0, column=2, padx=5, pady=5)

    button3 = Button(frame_main4, text="FULL P2 \nSTAT RESET", font=("Courier", 8, "bold italic"), command = fullreset2, bg="purple") 
    button3.grid(row=4, column=0, padx=5, pady=5)

    button = Button(frame_main5, text="Leaderboard", font=("Courier", 8, "bold italic"), command = showleaders, bg="Gold") 
    button.grid(row=3, column=0, padx=5, pady=5)

    window.mainloop()   
def enterform():
    ulist=[word.rstrip().split("|") for word in open('logindatabase.txt')] 
    pas, user=password.get(), username.get().lower()     
    login=False 
    while login==False: 
            for j in range(len(ulist)): 
                if user==ulist[j][0].lower() and pas==ulist[j][1]: 
                    print("\n*********************************************\nUSERNAME AND PASSWORD ARE CORRECT.\n + USERNAME:\t"+str(user)+"\n + PASSWORD:\t"+str(pas)+"\n*********************************************\n") 
                    myroot.destroy() 
                    thefullprogram() 
                    login=True
                    print("Thank you for playing.\nProgram will close in **20 SECONDS**")
                    clear('testfile1.txt')
                    clear('testfile2.txt')
                    clear('scorekeeper1.txt')
                    clear('scorekeeper2.txt')
                    time.sleep(20.5)
                    exit();                    
                else:
                    login=True
    print("\n\t- INCORRECT LOGIN DETAILS.\n \t- TRY AGAIN TO ACCESS GAME.")
    username.delete(0,END)
    password.delete(0,END) 

myroot = Tk() 
myroot.title("The Login Page") 
myroot.resizable(False, False) 
myroot.geometry("250x220") 
 
frame_grid = Frame(myroot) 
frame_grid.grid(row=0, column=0, columnspan=2, padx=30, pady=10)                 

frame_grid2 = Frame(myroot) 
frame_grid2.grid(row=1, column=0, columnspan=2, padx=30, pady=10) 

frame_grid3 = Frame(myroot) 
frame_grid3.grid(row=3, column=0, columnspan=2, padx=30, pady=10) 

Label(frame_grid, text="-=|Login Form|=-", font=("Courier", 14, "bold")).grid(row=0, column=0, padx=0, pady=0,) 

Label(frame_grid2, text="Username: ", font=("Courier", 10)).grid(row=0, column=0, padx=0, pady=0) 
Label(frame_grid2, text="Password: ", font=("Courier", 10)).grid(row=1, column=0, padx=0, pady=0) 
  
username = Entry(frame_grid2, width= 14, bg = "White",) 
username.grid(row=0, column=1, padx=5, pady=5) 
 
password = Entry(frame_grid2, width= 14, bg = "White", show="*") 
password.grid(row=1, column=1, padx=5, pady=5) 
 
enter_button = Button(frame_grid3, text ="Enter", width= 8, command=enterform, fg="Green") 
enter_button.grid(row=3, column=1, padx=5, pady=5) 
 
button = Button(frame_grid3, text="Exit", font=("Courier", 8, "bold italic"), command = myroot.destroy,fg="red", bg="white") 
button.grid(row=3, column=0, padx=5, pady=5)

myroot.mainloop()

