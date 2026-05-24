import pgzrun, random,pyautogui

import firebase_admin
from firebase_admin import credentials, db

cred = credentials.Certificate("shooting-game-4ac81-firebase-adminsdk-fbsvc-bb0c1c1d34.json")
if not firebase_admin._apps:

    firebase_admin.initialize_app(cred,{
        "databaseURL":
        "https://shooting-game-4ac81-default-rtdb.firebaseio.com"
    })
ref=db.reference("highestscore")
 
WIDTH,HEIGHT=pyautogui.size()
player=Actor("ribbon.png")
player.pos=WIDTH/2,100
characters=["shark","mollies","fringehead","pirannah", "dragonfish","treasure"]

speed=5
seashells=[]
score=0
life=3
highestscore=0
treasure=0
gamestate="start"
def save_highestscore(score):
    try:
        ref = db.reference("highestscore")

        old = ref.get()
        print(old)
        if old is None or score > old:
            ref.set(score)
            print("Highestscore Updated!")
    except Exception as e:
        print(e)


# get highest score
def get_highestscore():
    try:
        ref = db.reference("highestscore")
        s=ref.get()
        print (s)
        return s
    except Exception as e:
        print (e)
        return 0

print("Highest Score:", get_highestscore())    

def draw():
    screen.blit("sea.png",(0,0))
    if gamestate=="start":
        screen.blit("ribbon",(200,300))
        screen.blit("shark",(WIDTH-300,300))
        screen.blit("treasure",(WIDTH/2,300))
        screen.draw.text("Welcome to Abyssal Depths\n  press space to start\n Move the Queen fish using left and right arrow key\n Press space to shoot\n You have 3 lives and you can collect more once you have 100 treasure score\n Protect the queen from the monster fishes or else she loses lives\n shoot enemies to score\n collect treasure for treasure score\n NOW YOU ARE GOOD TO GO! ",center=(WIDTH/2,HEIGHT/2),fontsize=25)

    elif gamestate=="play":
        player.draw()
        for i in monsters:
            i.draw()
        for i in gems:
            i.draw()
        screen.draw.text("score->"+str(score),(50,50),fontsize=30)
        screen.draw.text("highestscore->{}".format(str(highestscore)),(50,100),fontsize=30)
        screen.draw.text(f"Lives->{life}",(300,50),fontsize=30)
        screen.draw.text(f"treasure->{treasure}",(WIDTH-300,50),fontsize=30)

    else:
        screen.draw.text("GAME OVER!\n Press space to start over.",center=(WIDTH/2,HEIGHT/2),fontsize=40)
def update():
    global score,highestscore,life,treasure,gamestate
    
    if gamestate=="play":
        if keyboard.left:
            player.x-=10
        if keyboard.right:
            player.x+=10
        if player.y <0:
            player.y=WIDTH
        if player.y>WIDTH:
            player.y=0
        if treasure>100:
            treasure-=100
            life+=1
        if score>highestscore:
            highestscore=score    
            
   









pgzrun.go()