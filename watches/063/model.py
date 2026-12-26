# Bulgari Octo Finissimo 102713. Case 150 units = 40 mm, so 1 mm = 3.75 units. 5.15 mm = 19 units thick.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"061"))
from parts61 import *
from math import sqrt
T1,T2,T3,T4='#aeadaa','#bfbebb','#9b9a97','#cfcecb'
F=Front('063/front.svg')
B=[(56.5,-64.6),(74.9,-44.6),(74.9,44.6),(56.5,64.6),(40.5,64.6),(40.5,74.4),(-40.5,74.4),(-40.5,64.6),(-56.5,64.6),(-74.9,44.6),(-74.9,-44.6),(-56.5,-64.6),(-40.5,-64.6),(-40.5,-74.4),(40.5,-74.4),(40.5,-64.6)]
R=74.5;t=R*(sqrt(2)-1);oc=[(t,-R),(R,-t),(R,t),(t,R),(-t,R),(-R,t),(-R,-t),(-t,-R)];sc=lambda P,k:[(x*k,y*k) for x,y in P]
xo=plin([(0,74.9),(44,74.9),(48,70.9),(74,70.9),(87,57)])
parts=[solid([(sc(oc,.965),0),(sc(oc,.975),1.2)],T1,None,1.1,bias=-14,bottom=T1),solid([(B,1),(B,11.5)],T1,T2,1.6),
 solid([(oc,11.5),(oc,13.8)],T3,T2,1.3,layer=1),
 body(circle(73.6),[(0,13.6),(0,17.2),(-1.2,18.4)],T1,cap=T1,s=1.4,layer=1),
 flat(F,(12,len(F.kids)-1),18.4),
 body(circle(59),[(0,18.3),(-.6,19.3)],GL,s=1,layer=1,views=SIDES,bias=5),
 turned_part(90,[(70,6),(76,6),(76,9.6),(82.4,9.6),(83.3,8.6)],8.8,T2,T2,s=1.1,ridges=14,rr=(76,82.4,9.6),bias=6),
 turned_part(90,[(83.3,6.6),(85,6.6)],8.8,'#4a4d57','#5a5d68',s=1.1,bias=9)]
prof=[(44,11.5),(66,11),(76,8.8),(87,2.2),(86,-1.4),(79,-3.4),(68,-2.6),(61,1),(44,1)]
parts+=lugs(prof,56.5,xo,T2,T1,T3,crease=(0,3,5,8))
curve=smooth([(64.8,11.2),(74,10),(82,7),(91,1.6),(100,-5.6),(109,-14.4),(118,-25),(126,-36)])
half=plin([(0,56),(80,56),(144,47)])
parts+=Bracelet(curve,half,8.5,T1,T2,None,F,[0,1],joints=(78,91,108.5)).parts()
if __name__=='__main__':
    q=lambda px,py:(100+(py-475)/290*57,140-(px-640)/330*57)
    a=''
    for v in(1,-1):
        for h in(1,-1):
            a+=f'<rect x="{f(100+h*48.2-7.8)}" y="{f(140+v*71.3-6.7)}" width="15.6" height="13.4" fill="{T4}" stroke="{INK}" stroke-width="1.1"/>'
    a+=P('M'+'L'.join(f'{f(100+x*.975)} {f(140+y*.975)}' for x,y in oc)+'Z',T2,1.4)
    for x,y in((32,62),(62,32)):
        for h in(1,-1):
            for v in(1,-1):
                X,Y=100+h*x,140+v*y;a+=C(3.7,'#4a4a4c',.8,x=X,y=Y)+P('M'+'L'.join(f'{f(X+2.5*cos(D(60*i+10)))} {f(Y+2.5*sin(D(60*i+10)))}' for i in range(6))+'Z','#e4e3e0',.6)
    a+=arcbar(66,-104,-76,2.4,T3)+arcbar(66,76,104,2.4,T3)+arcbar(66,-138,-125,1.6,T3)+arcbar(66,-55,-43,1.6,T3)
    a+=C(58,'#6d6c6a',1.3)+'<clipPath id="w63b"><circle cx="100" cy="140" r="56.8"/></clipPath><g clip-path="url(#w63b)">'
    a+=C(56.8,'#dadbdc',0)+P(''.join(f'M{x} 80V200' for x in range(45,158,7)),'none',.7,'#bfc1c3')
    line=lambda L:'M'+'L'.join(f'{f(x)} {f(y)}' for x,y in (q(*p) for p in L))
    a+=P(line([(622,185),(622,265),(604,285),(612,316),(640,322),(640,440),(660,468),(640,500),(640,535)]),'none',2.2,'#5d5f62')+P(line([(1000,455),(915,455),(870,430),(825,455),(815,495),(770,540)]),'none',2.2,'#5d5f62')+P(line([(490,395),(440,440),(415,515),(378,540),(400,590),(385,670)]),'none',2.2,'#5d5f62')
    bx,by=q(475,318);a+=C(15.5,'#77797c',1,x=bx,y=by)+C(12.6,'none',2.2,'#c79a45',x=bx,y=by)+P(''.join(f'M{f(bx)} {f(by)}L{f(bx+12*sin(D(k)))} {f(by-12*cos(D(k)))}' for k in(20,140,260)),'none',1.4,'#c79a45')
    x1,y1=q(552,215);x2,y2=q(356,380);a+=P(f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}','none',5.4,INK,'stroke-linecap="round"')+P(f'M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}','none',3.8,'#eceded','stroke-linecap="round"')+C(5,'#eceded',.9,x=bx,y=by)+C(1.8,'#a8386b',.6,x=bx,y=by)+screw(x1,y1,2.6,20,'#8f9194',.7)+screw(x2,y2,2.6,20,'#8f9194',.7)
    rx,ry=q(670,645);a+=C(23.6,'#8a8c8f',1.3,x=rx,y=ry)+C(21.6,'#c9cbcd',.8,x=rx,y=ry)
    a+=P(f'M{f(rx)} {f(ry-21.6)}A21.6 21.6 0 0 0 {f(rx)} {f(ry+21.6)}Z','#a3a5a8',.8)+C(9,'#d9dadc',1,x=rx,y=ry)+C(8,'none',1.3,'#8f9194',x=rx,y=ry,more='stroke-dasharray="1 .8"')+screw(rx,ry,4,30,'#8f9194',.8)
    gx,gy=q(756,606);a+=C(7.4,'#77797c',.9,x=gx,y=gy)+C(3,'#b9bbbe',.7,x=gx,y=gy)
    for p in((780,292),(778,338),(668,378),(727,411),(823,411),(885,395),(773,486),(550,473),(467,467),(415,548),(511,574),(895,522),(829,571)):
        x,y=q(*p);a+=C(1.9,'#a3489c',.6,x=x,y=y)
    for p in((594,246),(574,380),(376,423),(360,602),(411,672),(944,436),(944,478),(770,532),(818,525),(857,659),(700,200),(482,718)):
        x,y=q(*p);a+=screw(x,y,2.5,40,'#8f9194',.7)
    a+='</g>'+C(56.8,'none',.9)
    back(63,'0-10',a)
    info(63,basis=dict(back='photo',side='photo'),thickness_mm=5.15,width_mm=40,
     back='A wide round window in an eight-sided titanium plate with eight small six-sided screws. The flat movement has pale stripes, purple jewels and a golden balance wheel. A small round winding weight sits on the side away from the crown.',
     side='Extremely thin, about one eighth of the width. The round ring lies on a thin octagon, on a flat case side. The four corner blocks point down and are cut in facets. The small crown at 3 has a dark end.',
     sources=[dict(title='European Watch Company, Octo Finissimo 102713',url='https://www.europeanwatch.com/watch/bulgari-102713-bgo40c14ttxtauto-octo-finissimo-extra-thin-grey-bl-55679')],
     front_corrected='Drawn again from a front photo: case outline with four corner blocks, eight-sided dial inside the round ring, wide bracelet links, small seconds without a circle or bars at 7 and 8, larger numerals and crown.')
    json.dump({"facts":{"ring":"Smooth round titanium ring on a thin octagon","small_dials":"Small seconds between 7 and 8, no circle"},
     "description":"A very thin, all-grey titanium watch. A round ring lies on an octagon and frames an eight-sided dial. The case has four cut corner blocks that hold the bracelet. The matt grey dial has thin black bars and tall figures at 12 and 6. Small seconds sit low on the left.",
     "parts":[dict(name=n,text=t_) for n,t_ in (("Case","Matt grey titanium, 40 mm wide and just over 5 mm thick. Straight sides, with many flat, sloping faces."),("Lugs","Four corner blocks with cut corners. The bracelet sits between them without a gap."),("Crown and buttons","Small ridged titanium crown at 3 with a dark ceramic end. No buttons."),("Ring","Smooth, wide, round and matt grey, with no marks. Thin corners of an octagon show around it."),("Glass","Flat clear glass."),("Dial","Eight-sided inside the round ring, in matt titanium grey, almost the same colour as the case."),("Lettering","One dark bar under the 12 stands in for the brand name."),("Hour markers","Long, thin black bars at 1 to 5 and 9 to 11. There are none at 7 and 8, where the small seconds sit."),("Arabic numerals","Tall, narrow black 12 and 6. No other numerals."),("Hour hand","Black, pointed, with an open centre and a wide base."),("Minute hand","Same black open shape, longer."),("Seconds hand","No seconds hand in the centre. A small black pointed one runs on the small seconds."),("Small dials","Small seconds between 7 and 8: only twelve short black lines, without a circle."),("Date","None."),("Band","Wide titanium links across the full width, with a sunken strip in the middle of each joint. It gets narrower away from the case."),("Join","Built into the case: the first link fits between the corner blocks without a gap."))],
     "identify":["A round ring on an octagon with an eight-sided dial, everything in one matt grey, and small seconds between 7 and 8.","The Royal Oak is also eight-sided, but shows eight screws and a squared dial pattern."]},open(HERE+'/063/text_fix.json','w'),indent=1)
    sheet(63,parts)
