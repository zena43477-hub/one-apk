import pygame
import datetime
import time
import random
WIDTH = 720
HEIGHT = 1280
b = pygame.transform.smoothscale(images.fon, (WIDTH, HEIGHT))
ping = Actor("ping")
ping.pos = (360, 750)

tracks = ["h","h1", "h2", "h3"]
track = 0
music_on = True

ks = Actor("7")           
ks.pos = (360, 300)
mus = Actor("45")           
mus.pos = (365, 100)

k11 = Actor("11")    
k11.pos = (255, 300)


k12 = Actor("12")           
k12.pos = (470, 300)

k1 = Actor("k")
k1.pos = (100, 1100)

n1 = Actor("n")
n1.pos = (360, 1100)
busy = False
b1 = Actor("b")
b1.pos = (620, 1100)
i=0
dt=0
count=1
dd=0
j=0
n=0
music.play("h")
v = Actor("v")
v.pos = (620, 110)
b11 = pygame.transform.smoothscale(images.x1, (WIDTH, HEIGHT))

background = b11

dr = Actor("dr")
dr.pos = (360, 200)
drr = Actor("drr")
drr.pos = (360, 400)
drrr = Actor("drr")
drrr.pos = (360, 600)

fv = Actor("nm")
fv.pos = (110, 110)
c = Actor("c")
c.pos = (400, 120)

cv = pygame.transform.smoothscale(images.fj, (WIDTH, HEIGHT))

cvv = pygame.transform.smoothscale(images.r66, (WIDTH, HEIGHT))

ffv = Actor("nm")
ffv.pos = (110, 110)




vx = Actor("z")
vx.pos = (580, 500)



t=0

l = False

ping1 = Actor("m1")
ping1.pos = (360, 750)
ping2 = Actor("a")
ping2.pos = (360, 750)
ping3 = Actor("bb")
ping3.pos = (360, 750)

ping3m = Actor("ping")
ping3m.pos = (380, 900)
ping3m11 = Actor("p1")
ping3m11.pos = (380, 850)
ping3m1 = Actor("p5")
ping3m1.pos = (380, 850)
ping3m111 = Actor("p4")
ping3m111.pos = (380, 850)
ping3m1111 = Actor("p3")
ping3m1111.pos = (380, 850)
ping3m1111s = Actor("h")
ping3m1111s.pos = (380, 850)
ping3m1111sg = Actor("p2")
ping3m1111sg.pos = (380, 850)


ping3m1111sgh = Actor("j")
ping3m1111sgh.pos = (380, 850)
ping3m1111sghj = Actor("jp")
ping3m1111sghj.pos = (380, 850)


pbj = Actor("j7")
pbj.pos = (180, 600)



def draw():
    global g,background,n,j,l,i,t,music_on,track,b



    screen.blit(background, (0, 0)) 
    if t==12:
        
        t=0

    if t==-1:
        
        t=11
        
    if i==6:
        
        i=0
    if t==0 and background is cv:
        pbj.image = "j7"
        pbj.draw()
        b = pygame.transform.smoothscale(images.fon, (WIDTH, HEIGHT))

    
    if t==1 and background is cv:
        
        pbj.image = "h8"
        pbj.draw()
        b = pygame.transform.smoothscale(images.r66, (WIDTH, HEIGHT))

    
    if t==2 and background is cv:
        pbj.image = "h87"
        pbj.draw()
        b = pygame.transform.smoothscale(images.t78, (WIDTH, HEIGHT))

    
    if t==3 and background is cv:
        pbj.image = "h99"
        pbj.draw()
        b = pygame.transform.smoothscale(images.t17, (WIDTH, HEIGHT))

    
    if t==4 and background is cv:
        pbj.image = "h98"
        pbj.draw()
        b = pygame.transform.smoothscale(images.t54, (WIDTH, HEIGHT))

    
    if t==5 and background is cv:
        pbj.image = "h9"
        pbj.draw()
        b = pygame.transform.smoothscale(images.t56, (WIDTH, HEIGHT))

    
    if t==6 and background is cv:
        pbj.image = "h47"
        pbj.draw()
        b = pygame.transform.smoothscale(images.t8, (WIDTH, HEIGHT))

    
    if t==7 and background is cv:
        pbj.image = "h48"
        pbj.draw()
        b = pygame.transform.smoothscale(images.t9, (WIDTH, HEIGHT))

    
    if t==8 and background is cv:
        pbj.image = "h49"
        pbj.draw()
        b = pygame.transform.smoothscale(images.t3, (WIDTH, HEIGHT))
    
    if t==9 and background is cv:
        pbj.image = "h41"
        pbj.draw()
        b = pygame.transform.smoothscale(images.h33, (WIDTH, HEIGHT))
    
    if t==10 and background is cv:
        pbj.image = "h42"
        pbj.draw()
        b = pygame.transform.smoothscale(images.h34, (WIDTH, HEIGHT))
    
    if t==11 and background is cv:
        pbj.image = "h44"
        pbj.draw()
        b = pygame.transform.smoothscale(images.h23, (WIDTH, HEIGHT))
    
            

    if i==5:
        if background is b and i==5:
            
            
            ping3m1111sgh.draw()
            k1.draw()
            b1.draw()
            v.draw()
            c.draw()
            fv.draw()
            screen.draw.text(
            str(j),
            center=(350, 105),
            fontsize=70,
            color="red"
       )   
            screen.draw.text(
            str(n),
            center=(590, 105),
            fontsize=70,
            color="red"
      )

    if i==4:
        if background is b and i==4:
            
            ping3m1111s.draw()
            k1.draw()
            n1.draw()
            b1.draw()
            v.draw()
            c.draw()
            fv.draw()
            screen.draw.text(
            str(j),
            center=(350, 105),
            fontsize=70,
            color="red"
       )   
            screen.draw.text(
            str(n),
            center=(590, 105),
            fontsize=70,
            color="red"
      )




    
    if i==3:  
        if background is b and i==3:
            
            
            ping3.draw()
            k1.draw()
            n1.draw()
            b1.draw()
            v.draw()
            c.draw()
            fv.draw()
            screen.draw.text(
            str(j),
            center=(350, 105),
            fontsize=70,
            color="red"
       )   
            screen.draw.text(
            str(n),
            center=(590, 105),
            fontsize=70,
            color="red"
      )


    
    if i==2:
        if background is b and i==2:
            ping2.draw()
            k1.draw()
            n1.draw()
            b1.draw()
            v.draw()
            c.draw()
            fv.draw()
            screen.draw.text(
            str(j),
            center=(350, 105),
            fontsize=70,
            color="red"
       )   
            screen.draw.text(
            str(n),
            center=(590, 105),
            fontsize=70,
            color="red"
      )
            
    
    if i==1:
        if background is b and i==1:
            
            ping1.draw()
            k1.draw()
            n1.draw()
            b1.draw()
            v.draw()
            c.draw()
            fv.draw()
            screen.draw.text(
            str(j),
            center=(350, 105),
            fontsize=70,
            color="red"
       )   
            screen.draw.text(
            str(n),
            center=(590, 105),
            fontsize=70,
            color="red"
      )
            
        
            
    if background is cv and i==0:
        mus.draw()
        ks.draw()
        ping3m1111.draw()
        ffv.draw()
        vx.draw()
        k11.draw()
        k12.draw()
        

    if background is cv and i==1:
        ping3m1.draw()
        
        mus.draw()
        ks.draw()
        ffv.draw()
        vx.draw()
        k11.draw()
        k12.draw()
        



    if background is cv and i==2:
        mus.draw()
        ks.draw()
        
        ping3m11.draw()
        ffv.draw()
        vx.draw()
        k11.draw()
        k12.draw()
        
        
       
       

    if background is cv and i==3:
        ping3m111.draw()
        ffv.draw()
        vx.draw()
        mus.draw()
        ks.draw()
        k11.draw()
        k12.draw()
        
    if background is cv and i==4:
        ping3m1111sg.draw()
        ffv.draw()
        vx.draw()
        mus.draw()
        ks.draw()
        k11.draw()
        k12.draw()

    if background is cv and i==5:
        ping3m1111sghj.draw()
        ffv.draw()
        vx.draw()
        mus.draw()
        ks.draw()
        k11.draw()
        k12.draw()
        



    

    if background == b11:
        dr.draw()
        drr.draw()
        
        
         
    
    
    #if background is cv and i==1:
      #  ping3m.image = "bb"
      #  ffv.draw()
       # vx.draw()
      #  vv.draw()
      #  vvv.draw()
        


        
        
    if background is b and i==0:
         
        
         ping.draw()
         k1.draw()
         n1.draw()
         b1.draw()
         v.draw()
         c.draw()
         fv.draw()
         screen.draw.text(
        str(j),
        center=(350, 105),
        fontsize=70,
        color="red"
    )   
         screen.draw.text(
        str(n),
        center=(590, 105),
        fontsize=70,
        color="red"
    )   
    
def anim111():
    ping.image = "m"
    clock.schedule(anim2, 2)
        
def anim11():
    ping.image = "ping4"
    clock.schedule(anim2, 2)


def anim1():
    ping.image = "ping5"
    clock.schedule(anim2, 2)

def anim2():
    global busy
    ping.image = "ping"
    busy = False




def anim111x():
    ping1.image = "m5"
    clock.schedule(anim2x, 2)
        
def anim11x():
    ping1.image = "mmmm"
    clock.schedule(anim2x, 2)


def anim1x():
    ping1.image = "m2"
    clock.schedule(anim2x, 2)

def anim2x():
    global busy
    ping1.image = "m1"
    busy = False
        



def anim111xa():
    ping2.image = "px3"
    clock.schedule(anim2xa, 2)
        
def anim11xa():
    ping2.image = "a3"
    clock.schedule(anim2xa, 2)


def anim1xa():
    ping2.image = "a5"
    clock.schedule(anim2xa, 2)

def anim2xa():
    global busy
    ping2.image = "a"
    busy = False






def anim111xab():
    ping3.image = "b6"
    clock.schedule(anim2xab, 2)
        
def anim11xab():
    ping3.image = "b3"
    clock.schedule(anim2xab, 2)


def anim1xab():
    ping3.image = "b5"
    clock.schedule(anim2xab, 2)

def anim2xab():
    global busy
    ping3.image = "bb"
    busy = False








def anim111xaba():
    ping3m1111s.image = "h6"
    clock.schedule(anim2xaba, 2)
        
def anim11xaba():
    ping3m1111s.image = "h3"
    clock.schedule(anim2xaba, 2)


def anim1xaba():
    ping3m1111s.image = "h5"
    clock.schedule(anim2xaba, 2)

def anim2xaba():
    global busy
    ping3m1111s.image = "h"
    busy = False




def anim111xabas():
    ping3m1111sgh.image = "j6"
    clock.schedule(anim2xabas, 2)
        
def anim11xabas():
    ping3m1111sgh.image = "j3"
    clock.schedule(anim2xabas, 2)


def anim1xabas():
    ping3m1111sgh.image = "j5"
    clock.schedule(anim2xabas, 2)

def anim2xabas():
    global busy
    ping3m1111sgh.image = "j"
    busy = False

def next_music():
    global track, music_on
    track = (track + 1) % len(tracks)
    music.play(tracks[track])
    music_on = True

def toggle_music():
    global music_on
    if music_on:
        music.pause()
    else:
        music.unpause()
    music_on = not music_on
def on_mouse_down(pos):
    global g,background,f,count,dd,dt,j,n,busy,l,i,t
    
    if mus.collidepoint(pos) and background in (cv, cvv):

        next_music()
        return
    if busy:          
        return

    if k11.collidepoint(pos) and background is cv:
        t-=1
        sounds.m1.play()
        return
        
    if k12.collidepoint(pos) and background is cv:
        t+=1
        sounds.m1.play()
        return

    if vx.collidepoint(pos) and background is cv:

        i+=1
        sounds.m1.play()
        return


    
        
    if dr.collidepoint(pos) and background is b11:
        background=b
        return
        
    if drr.collidepoint(pos) and background is b11:
        background=cv
        return

    if ffv.collidepoint(pos) and background is cv:
        background=b11
        return
    
    if fv.collidepoint(pos) and background is b:
        background=b11
        return


        
    if b1.collidepoint(pos) and background is b and i==0:
        dd = 0
        count = 0
        dt+=1
        
        if dt >= 4:
            ping.image = "ping3"
            j+=1
            clock.schedule(anim11, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[63, 63, 33]
        )[0]
        sounds.m1.play()
        busy = True
        if background is b and g == "Ножницы":
            ping.image = "ping3"
            j+=1
            clock.schedule(anim11, 2)

        elif background is b and g == "Бумага":
            ping.image = "ping1"
            clock.schedule(anim111, 2)
            
        elif background is b and g == "Камень":
            ping.image = "ping2"
            n+=1
            clock.schedule(anim1, 2)
        return

    if n1.collidepoint(pos) and background is b and i==0:
        count = 0
        dd += 1
        dt=0
        busy = True
        if dd >= 4:
            ping.image = "ping2"
            j+=1
            clock.schedule(anim11, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[63, 33, 63]
        )[0]
        sounds.m1.play()
        
        if background is b and g == "Ножницы":
            ping.image = "ping3"
            clock.schedule(anim111, 2)

        elif background is b and g == "Бумага":
            ping.image = "ping1"
            n+=1
            clock.schedule(anim1, 2)
            
        elif background is b and g == "Камень":
            ping.image = "ping2"
            j+=1
            clock.schedule(anim11, 2)
        return
  
    if k1.collidepoint(pos) and background is b and i==0:
        busy = True
        count += 1
        dd = 0
        dt=0
        if count >= 4:
            ping.image = "ping1"
            j+=1
            clock.schedule(anim11, 2)
            return
      
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[33, 63, 63]
        )[0]
        sounds.m1.play()
        
        
        if background is b and g == "Ножницы":
            ping.image = "ping3"
            n+=1
            clock.schedule(anim1, 2)

        elif background is b and g == "Бумага":
            ping.image = "ping1"
            j+=1
            clock.schedule(anim11, 2)
            
        elif background is b and g == "Камень":
            ping.image = "ping2"
            clock.schedule(anim111, 2)
        return











    if b1.collidepoint(pos) and background is b and i==1:
        dd = 0
        count = 0
        dt+=1
        
        if dt >= 4:
            ping1.image = "mm"
            j+=1
            clock.schedule(anim11x, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[63, 63, 33]
        )[0]
        sounds.m1.play()
        busy = True
        if background is b and g == "Ножницы":
            ping1.image = "mm"
            j+=1
            clock.schedule(anim11x, 2)

        elif background is b and g == "Бумага":
            ping1.image = "mmmmm"
            clock.schedule(anim111x, 2)
            
        elif background is b and g == "Камень":
            ping1.image = "mmm"
            n+=1
            clock.schedule(anim1x, 2)
        return
    
    if n1.collidepoint(pos) and background is b and i==1:
        count = 0
        dd += 1
        dt=0
        busy = True
        if dd >= 4:
            ping1.image = "mmm"
            j+=1
            clock.schedule(anim11x, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[63, 33, 63]
        )[0]
        sounds.m1.play()
        
        if background is b and g == "Ножницы":
            ping1.image = "mm"
            clock.schedule(anim111x, 2)

        elif background is b and g == "Бумага":
            ping1.image = "mmmmm"
            n+=1
            clock.schedule(anim1x, 2)
            
        elif background is b and g == "Камень":
            ping1.image = "mmm"
            j+=1
            clock.schedule(anim11x, 2)
        return
        
    if k1.collidepoint(pos) and background is b and i==1:
        busy = True
        count += 1
        dd = 0
        dt=0
        if count >= 4:
            ping1.image = "mmmmm"
            j+=1
            clock.schedule(anim11x, 2)
            return
      
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[33, 63, 63]
        )[0]
        sounds.m1.play()
        
        
        if background is b and g == "Ножницы":
            ping1.image = "mm"
            n+=1
            clock.schedule(anim1x, 2)

        elif background is b and g == "Бумага":
            ping1.image = "mmmmm"
            j+=1
            clock.schedule(anim11x, 2)
            
        elif background is b and g == "Камень":
            ping1.image = "mmm"
            clock.schedule(anim111x, 2)
        return









    

    if b1.collidepoint(pos) and background is b and i==2:
        dd = 0
        count = 0
        dt+=1
        
        if dt >= 4:
            ping2.image = "a2"
            j+=1
            clock.schedule(anim11xa, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[43, 63, 33]
        )[0]
        sounds.m1.play()
        busy = True
        if background is b and g == "Ножницы":
            ping2.image = "a2"
            j+=1
            clock.schedule(anim11xa, 2)

        elif background is b and g == "Бумага":
            ping2.image = "a4"
            clock.schedule(anim111xa, 2)
            
        elif background is b and g == "Камень":
            ping2.image = "a1"
            n+=1
            clock.schedule(anim1xa, 2)
        return

    if n1.collidepoint(pos) and background is b and i==2:
        count = 0
        dd += 1
        dt=0
        busy = True
        if dd >= 4:
            ping2.image = "a1"
            j+=1
            clock.schedule(anim11xa, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[63, 33, 63]
        )[0]
        sounds.m1.play()
        
        if background is b and g == "Ножницы":
            ping2.image = "a2"
            clock.schedule(anim111xa, 2)

        elif background is b and g == "Бумага":
            ping2.image = "a4"
            n+=1
            clock.schedule(anim1xa, 2)
            
        elif background is b and g == "Камень":
            ping2.image = "a1"
            j+=1
            clock.schedule(anim11xa, 2)
        return
        
    if k1.collidepoint(pos) and background is b and i==2:
        busy = True
        count += 1
        dd = 0
        dt=0
        if count >= 4:
            ping2.image = "a4"
            j+=1
            clock.schedule(anim11xa, 2)
            return
      
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[33, 63, 63]
        )[0]
        sounds.m1.play()
        
        
        if background is b and g == "Ножницы":
            ping2.image = "a2"
            n+=1
            clock.schedule(anim1xa, 2)

        elif background is b and g == "Бумага":
            ping2.image = "a4"
            j+=1
            clock.schedule(anim11xa, 2)
            
        elif background is b and g == "Камень":
            ping2.image = "a1"
            clock.schedule(anim111xa, 2)
        return








    if b1.collidepoint(pos) and background is b and i==3:
        dd = 0
        count = 0
        dt+=1
        
        if dt >= 4:
            ping3.image = "b2"
            j+=1
            clock.schedule(anim11xab, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[43, 63, 33]
        )[0]
        sounds.m1.play()
        busy = True
        if background is b and g == "Ножницы":
            ping3.image = "b2"
            j+=1
            clock.schedule(anim11xab, 2)

        elif background is b and g == "Бумага":
            ping3.image = "b4"
            clock.schedule(anim111xab, 2)
            
        elif background is b and g == "Камень":
            ping3.image = "b1"
            n+=1
            clock.schedule(anim1xab, 2)
        return
    
    if n1.collidepoint(pos) and background is b and i==3:
    
        count = 0
        dd += 1
        dt=0
        busy = True
        if dd >= 4:
            ping3.image = "b1"
            j+=1
            clock.schedule(anim11xab, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[63, 33, 63]
        )[0]
        sounds.m1.play()
        
        if background is b and g == "Ножницы":
            ping3.image = "b2"
            clock.schedule(anim111xab, 2)

        elif background is b and g == "Бумага":
            ping3.image = "b4"
            n+=1
            clock.schedule(anim1xab, 2)
            
        elif background is b and g == "Камень":
            ping3.image = "b1"
            j+=1
            clock.schedule(anim11xab, 2)
        return
        
    if k1.collidepoint(pos) and background is b and i==3:
        busy = True
        count += 1
        dd = 0
        dt=0
        if count >= 4:
            ping3.image = "b4"
            j+=1
            clock.schedule(anim11xab, 2)
            return
      
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[33, 63, 63]
        )[0]
        sounds.m1.play()
        
        
        if background is b and g == "Ножницы":
            ping3.image = "b2"
            n+=1
            clock.schedule(anim1xab, 2)

        elif background is b and g == "Бумага":
            ping3.image = "b4"
            j+=1
            clock.schedule(anim11xab, 2)
            
        elif background is b and g == "Камень":
            ping3.image = "b1"
            clock.schedule(anim111xab, 2)
        return











    if b1.collidepoint(pos) and background is b and i==4:
        dd = 0
        count = 0
        dt+=1
        
        if dt >= 4:
            ping3m1111s.image = "h2"
            j+=1
            clock.schedule(anim11xaba, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[43, 63, 33]
        )[0]
        sounds.m1.play()
        busy = True
        if background is b and g == "Ножницы":
            ping3m1111s.image = "h2"
            j+=1
            clock.schedule(anim11xaba, 2)

        elif background is b and g == "Бумага":
            ping3m1111s.image = "h4"
            clock.schedule(anim111xaba, 2)
            
        elif background is b and g == "Камень":
            ping3m1111s.image = "h1"
            n+=1
            clock.schedule(anim1xaba, 2)
        return
        
    if n1.collidepoint(pos) and background is b and i==4:
    
        count = 0
        dd += 1
        dt=0
        busy = True
        if dd >= 4:
            ping3m1111s.image = "h1"
            j+=1
            clock.schedule(anim11xaba, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[63, 33, 63]
        )[0]
        sounds.m1.play()
        
        if background is b and g == "Ножницы":
            ping3m1111s.image = "h2"
            clock.schedule(anim111xaba, 2)

        elif background is b and g == "Бумага":
            ping3m1111s.image = "h4"
            n+=1
            clock.schedule(anim1xaba, 2)
            
        elif background is b and g == "Камень":
            ping3m1111s.image = "h1"
            j+=1
            clock.schedule(anim11xaba, 2)
        return
        
    if k1.collidepoint(pos) and background is b and i==4:
        busy = True
        count += 1
        dd = 0
        dt=0
        if count >= 4:
            ping3m1111s.image = "h4"
            j+=1
            clock.schedule(anim11xaba, 2)
            return
      
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[33, 63, 63]
        )[0]
        sounds.m1.play()
        
        
        if background is b and g == "Ножницы":
            ping3m1111s.image = "h2"
            n+=1
            clock.schedule(anim1xaba, 2)

        elif background is b and g == "Бумага":
            ping3m1111s.image = "h4"
            j+=1
            clock.schedule(anim11xaba, 2)
            
        elif background is b and g == "Камень":
            ping3m1111s.image = "h1"
            clock.schedule(anim111xaba, 2)
        return












    if b1.collidepoint(pos) and background is b and i==5:
        dd = 0
        count = 0
        dt+=1
        
        if dt >= 4:
            ping3m1111sgh.image = "j2"
            j+=1
            clock.schedule(anim11xabas, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[43, 63, 33]
        )[0]
        sounds.m1.play()
        busy = True
        if background is b and g == "Ножницы":
            ping3m1111sgh.image = "j2"
            j+=1
            clock.schedule(anim11xabas, 2)

        elif background is b and g == "Бумага":
            ping3m1111sgh.image = "j4"
            clock.schedule(anim111xabas, 2)
            
        elif background is b and g == "Камень":
            ping3m1111sgh.image = "j1"
            n+=1
            clock.schedule(anim1xabas, 2)
        return
    
    if n1.collidepoint(pos) and background is b and i==5:
    
        count = 0
        dd += 1
        dt=0
        busy = True
        if dd >= 4:
            ping3m1111sgh.image = "j1"
            j+=1
            clock.schedule(anim11xabas, 2)
            return
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[63, 33, 63]
        )[0]
        sounds.m1.play()
        
        if background is b and g == "Ножницы":
            ping3m1111sgh.image = "j2"
            clock.schedule(anim111xabas, 2)

        elif background is b and g == "Бумага":
            ping3m1111sgh.image = "j4"
            n+=1
            clock.schedule(anim1xabas, 2)
            
        elif background is b and g == "Камень":
            ping3m1111sgh.image = "j1"
            j+=1
            clock.schedule(anim11xabas, 2)
        return
        
    if k1.collidepoint(pos) and background is b and i==5:
        busy = True
        count += 1
        dd = 0
        dt=0
        if count >= 4:
            ping3m1111sgh.image = "j4"
            j+=1
            clock.schedule(anim11xabas, 2)
            return
      
            
        g = random.choices(
        ["Камень", "Ножницы", "Бумага"],
        weights=[33, 63, 63]
        )[0]
        sounds.m1.play()
        
        
        if background is b and g == "Ножницы":
            ping3m1111sgh.image = "j2"
            n+=1
            clock.schedule(anim1xabas, 2)

        elif background is b and g == "Бумага":
            ping3m1111sgh.image = "j4"
            j+=1
            clock.schedule(anim11xabas, 2)
            
        elif background is b and g == "Камень":
            ping3m1111sgh.image = "j1"
            clock.schedule(anim111xabas, 2)
        return



