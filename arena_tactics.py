# Simple Arena Tactics Prototype based on PDF 기모띠
import pygame, random
pygame.init()
W,H=1000,600
screen=pygame.display.set_mode((W,H))
font=pygame.font.SysFont('malgungothic',20)
clock=pygame.time.Clock()
T=90
ROLES=[('탑',120,20,1,4),('정글',100,18,1,8),('미드',80,25,3,6),('원딜',75,15,4,5),('서폿',95,12,2,5)]
class C:
    def __init__(self,n,pos,team,hp,atk,rng,spd):
        self.n=n;self.pos=pos;self.t=team;self.hp=hp;self.mhp=hp;self.atk=atk;self.r=rng;self.s=spd
alive=lambda a:a.hp>0
p1=[C(*r,(x,0),0) if False else None for x,r in enumerate(ROLES)]
p1=[C(r[0],(x,0),0,*r[1:]) for x,r in enumerate(ROLES)]
p2=[C(r[0],(x,3),1,*r[1:]) for x,r in enumerate(ROLES)]
units=p1+p2
turn_team=0;ap=3;msg='P1 차례'

def draw():
 screen.fill((20,20,30))
 for y in range(4):
  for x in range(8): pygame.draw.rect(screen,(60,60,80),(120+x*T,100+y*T,T-2,T-2))
 for u in units:
  if u.hp<=0: continue
  x,y=u.pos; c=(80,180,255) if u.t==0 else (255,100,100)
  pygame.draw.circle(screen,c,(165+x*T,145+y*T),30)
  screen.blit(font.render(u.n,1,(255,255,255)),(135+x*T,130+y*T))
  screen.blit(font.render(str(u.hp),1,(0,255,0)),(145+x*T,160+y*T))
 screen.blit(font.render(msg,1,(255,255,0)),(50,30))
 pygame.display.flip()
sel=None
running=True
while running:
 for e in pygame.event.get():
  if e.type==pygame.QUIT: running=False
  if e.type==pygame.MOUSEBUTTONDOWN:
   gx=(e.pos[0]-120)//T; gy=(e.pos[1]-100)//T
   for u in units:
    if u.hp>0 and u.pos==(gx,gy) and u.t==turn_team: sel=u
   if sel and ap>0:
    for en in units:
      if en.t!=turn_team and en.hp>0 and en.pos==(gx,gy):
        d=abs(sel.pos[0]-en.pos[0])+abs(sel.pos[1]-en.pos[1])
        if d<=sel.r:
          en.hp-=sel.atk; ap-=1; msg=f'{sel.n} 공격!';
   if ap<=0:
      turn_team=1-turn_team; ap=3; msg=f'P{turn_team+1} 차례'
 draw(); clock.tick(60)
pygame.quit()
