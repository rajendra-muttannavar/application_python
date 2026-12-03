import random

def game():
    print("you are playing game")
    score=random.randint(1, 100)
    #fetch high score
    with open("chapter9practiceset/highscore.txt")as f:
        highscore=f.read()
        if(highscore!=""):
            highscore=int(highscore)
        else:
            highscore=0

    print(f"your score:{score}")
    if(score>highscore):
        #write this highscore to file
        with open("chapter9practiceset/highscore.txt", "w")as f:
            f.write(str(score))

    return score

game()                    