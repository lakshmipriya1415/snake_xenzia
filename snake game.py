import turtle,time,random
delay=0.1
wn=turtle.Screen()
wn.title("snake Xania by priya")
wn.bgcolor('blue')#background color
wn.setup(width=600,height=600)
wn.tracer(0)#stop the default animations
#create snake head
head=turtle.Turtle()#create the head
head.speed(0)#control the animation speed donot
head.shape('square')
head.color('red')
head.goto(0,0)#togo the design position
head.penup()#it will not leave the traceer
head.direction='stop'#i will done by user so we give stop
#set up food
food=turtle.Turtle()
food.speed(0)
food.shape('circle')
food.color('white')
food.penup()#to remove(leave) the tracer
food.goto(random.randint(-290,290),random.randint(-290,290))#goto=>its tells where to start from(x axis and y aixs values are given
#score
score=0
pen=turtle.Turtle()
pen.speed(0)
pen.color('white')
pen.penup()
pen.goto(160,250)
pen.shape('square')
pen.write(f"SCORE:{score}",align='center',font=('courier',24,'bold'))#normal

def up():
    if head.direction!='down':
        head.direction='up'
def down():
    if head.direction!='up':
        head.direction='down'
def right():
    if head.direction!='left':
        head.direction='right'
def left():
    if head.direction!='right':
        head.direction='left'
wn.listen()
wn.onkeypress(up,'Up')
wn.onkeypress(down,'Down')
wn.onkeypress(right,'Right')
wn.onkeypress(left,'Left')
body=[]

def move():
    if head.direction=='up':
        y=head.ycor()#upward direction y axis
        head.sety(y+20)#y at 0,by using sety it set the pixel with 20(0+20) move with 20pixels
    if head.direction=='down':
        y=head.ycor()
        head.sety(y-20)
    if head.direction=='right':
        x=head.xcor()
        head.setx(x+20)
    if head.direction=='left':
        x=head.xcor()
        head.setx(x-20)
        
        
while True:
    wn.update()
    pen.hideturtle()
    if head.xcor()>290 or head.xcor()< -290 or head.ycor()>290 or head.ycor()< -290:
        time.sleep(2)
        head.direction='stop'
        head.goto(0,0)
        for i in body:
            i.goto(10000,10000)
        body.clear()
        score=0
        delay=0.1
        pen.clear()
        pen.write(f"SCORE:{score}",align='center',font=('courier',24,'bold'))
    if head.distance(food)<20:
        food.goto(random.randint(-290,290),random.randint(-290,290))
        new_body=turtle.Turtle()
        new_body.speed(0)
        new_body.shape('square')
        new_body.color('black')
        new_body.penup()
        body.append(new_body)
        score +=1
        delay-=0.01
        pen.clear()
        pen.write(f"SCORE:{score}",align='center',font=('courier',24,'bold'))
    for i in range(len(body)-1,0,-1):
        x=body[i-1].xcor()
        y=body[i-1].ycor()
        body[i].goto(x,y)
    if len(body)>0:
        x=head.xcor()
        y=head.ycor()
        body[0].goto(x,y)
    move()
    for i in body:#collision for body
        if i.distance(head)<20:
            time.sleep(2)
            head.direction='stop'
            head.goto(0,0)
            for i in body:
                i.goto(10000,10000)
            body.clear()
            score=0
            delay=0.1
            pen.clear()
            pen.write(f"SCORE:{score}",align='center',font=('courier',24,'bold'))
        
            
    time.sleep(delay)
    

wn.mainloop()#mandatory this will run everything in the main loop
