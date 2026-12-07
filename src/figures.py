"""Original vector helpers shared by every figure and the cover illustration."""
def path(d,stroke='#302b43',w=2,fill='none',extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def rect(x,y,w,h,col,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{col}"/>'
def circ(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def person(x,y,flip=1,kind=0):
    dark='#392e45';hair=dark;skin='#ab684b';shirt=['#a75456','#30605b','#645775','#ab6547'][kind%4]
    o=circ(0,-20,6.6,skin)+path('M-6 -19 Q-10 -31 1 -29 Q7 -29 7 -20 Q3 -22 1 -25 Q-1 -21 -6 -19',hair,1,hair)+path('M-4 -13 Q0 -15 4 -13 L10 9 Q5 13 -8 9 Z',shirt,1,shirt)
    if kind==0:o+=path('M4 -9 L12 -16 L24 -18',shirt,5)+path('M-3 -6 L10 -12 L15 -18',shirt,5)+path('M1 -17 L33 -19','#423048',2.7)+path('M-4 10 L-7 23 L-10 33 M5 10 L10 21 L13 33',dark,5)
    if kind==1:o+=path('M-1 -9 L8 -1 L19 -2 M3 -9 L14 -6 L15 -14',shirt,5)+path('M-4 10 L9 13 L10 28 M2 10 L15 14 L18 27',dark,5)+path('M-10 13 H8 M-8 13 L-10 29 M6 13 L9 29',dark,2.5)
    if kind==2:o+=path('M-4 -9 L-16 -15 L-23 -24 M4 -9 L15 -16 L21 -28',shirt,4)+path('M-3 10 L-14 22 L-29 23 M4 10 L8 22 L12 37',dark,4.5)+path('M-13 -13 L-28 -21','#e8a599',2)
    if kind==3:o+=path('M-3 -9 L8 1 L18 -1 M4 -9 L14 -8 L22 -12',shirt,5)+path('M-3 10 L-5 24 L-7 34 M4 10 L9 25 L10 34',dark,5)
    return f'<g transform="translate({x} {y}) scale({flip} 1)">{o}</g>'

P='#443b50';cream='#efc48b';plum='#766576';sage='#709487';floor='#b6a28f'
def start(name):
 return f'<svg class="story-art" viewBox="0 0 480 228" role="img" aria-label="原创主题插画：{name}"><defs><linearGradient id="g-{name}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f8e6b9"/><stop offset="1" stop-color="#e5b080"/></linearGradient></defs>'
def plant(x,y):
 return f'<g transform="translate({x} {y})">'+path('M-10 0h20l-4 20H-6z','none',0,'#ba8770')+path('M0 0v-38',sage,2)+path('M0-25Q-25-45-20-15Q-10-9 0-15 M0-32Q20-52 22-23Q10-16 0-22','none',0,sage)+'</g>'
def vignette():
 return '<ellipse cx="248" cy="199" rx="188" ry="14" fill="#ded8c8" opacity=".4"/>'
def windows(x,y):
 s=''
 for i in range(3):
  for j in range(2):s+=rect(x+j*16,y+i*18,7,10,'#d5c09e')
 return s

def art(kind):
 s=start(kind)+vignette()
 if kind=='下班去上课':
  s+=circ(386,44,22,'#e7c68b')+circ(377,38,19,'#f5f0e5')
  s+=path('M43 150V82h37V64h27v86m261 0V85h29V71h25v79','#d3cdbe',1,'#e8e2d5')
  s+=path('M52 167L289 167l147 22H181Z','none',0,'#ded5c6')
  s+=path('M312 80L404 57l38 24-93 23z',P,1,plum)+path('M312 80l37 24v82l-37-22z',P,1,'#8d7380')+path('M349 104l93-23v83l-93 23z',P,1,'#b0948a')
  s+=path('M361 112l61-15v62l-61 15z',P,1,'#f5d49a')+path('M392 104v61',plum,2)+path('M352 187l91-24 12 7-91 24z',P,1,'#806573')
  s+=rect(65,103,133,56,'#7c9b8b',10)+rect(70,108,120,24,'#b6c9b7',5)
  for x in (79,105,131,157):s+=rect(x,112,20,14,'#f0d49b',2)
  s+=circ(88,159,8,P)+circ(174,159,8,P)+path('M91 132h85', '#b0c4ad',2)
  s+=path('M57 167v-66l9-4',plum,2)+path('M56 93h15',cream,4)
  s+='<g transform="translate(240 148) scale(1.3)">'+person(0,0,1,3)+path('M10 5h16v17H10z',P,1,'#b69568')+'</g>'
  s+='<g transform="translate(289 136) scale(1.05)">'+person(0,0,-1,1)+'</g>'
  s+=path('M215 181Q272 195 327 176', '#c5b39c',1.2,extra='stroke-dasharray="3 7"')+plant(423,170)
 elif kind=='小小的料理课堂':
  s+=path('M95 43L329 43l55 29H150z',P,1,'#907f83')+path('M95 43l55 29v114l-55-30z',P,1,'#a18a85')+rect(151,73,234,112,'#e8b78c')
  s+=rect(168,83,193,68,'#f4d8a4')+rect(263,83,4,68,'#b3917e')+path('M169 91h189', '#c9a683',1)
  s+=path('M150 186h235l-66 23H88z',P,1,'#a8907f')
  s+='<g transform="translate(192 131) scale(1.18)">'+person(0,0,1,3)+'</g>'
  s+='<g transform="translate(287 131) scale(1.18)">'+person(0,0,-1,3)+'</g>'
  s+=path('M130 149h203l33 18H163z',P,1,'#d4b895')+path('M163 167h203v9H163z',P,1,'#937366')+path('M171 175v20m180-20v16',P,4)
  s+=path('M196 144h30l-4 11h-24z',P,1,'#80a09a')+path('M270 138h32v15h-32z',P,1,'#8d7a79')+path('M269 138q17-12 34 0','#6c636a',1,'#bdb096')
  for x in (279,290):s+=path(f'M{x} 126q-7-6 0-11q7-5 0-10','#fff1c5',1.7)
  for x in (229,238,246):s+=path(f'M{x} 149q4-9 9 0z', '#bb9775',.8,'#f7e4b8')
  s+=plant(115,159)+rect(352,127,8,22,'#b88564',2)+path('M356 129l-5-19m5 19 7-23', '#72835e',2)
 elif kind=='窗边的一小段旋律':
  s+=path('M126 38L344 38l37 25H163z',P,1,'#8d7b84')+path('M126 38l37 25v121l-37-24z',P,1,'#8f7e86')+rect(164,64,217,121,'#c6a18d')
  s+=rect(181,76,122,76,'#404459')+rect(187,82,110,64,'#4c5669')+circ(270,99,13,'#f5dfa5')+path('M209 88v55m35-55v55m-57-29h110','#9a8e87',2)
  for x,y in [(197,99),(225,93),(283,126),(267,132)]:s+=circ(x,y,1.3,'#e4d0ab')
  s+=path('M163 185h219l-68 25H91z',P,1,'#baa18b')
  s+=rect(236,130,95,25,P,2)+path('M236 155h95l13 9h-96z','#383145',1,'#ede0bb')
  for x in range(242,330,8):s+=path(f'M{x} 156l9 7','#615262',.8)
  s+=path('M250 164v30m81-30v20',P,4)+path('M228 154l-37 2v7h39',P,3,'#7e7277')
  s+='<g transform="translate(208 132) scale(1.38)">'+person(0,0,1,1)+'</g>'
  s+=plant(354,165)+path('M103 165v-64l15-5',plum,2)+path('M104 94h24l-4 8h-20z','none',0,cream)
 elif kind=='夜里的暖窗':
  s+=circ(376,39,20,'#e8c890')+circ(368,33,18,'#f5f0e5')
  s+=path('M109 56L331 30l48 28-223 27z',P,1,'#8b7785')+path('M109 56l47 29v104l-47-29z',P,1,'#6f6074')+path('M156 85l223-27v107l-223 27z',P,1,'#997d82')
  s+='<g transform="matrix(1,-.12,0,1,156,86)">'+rect(11,10,198,75,'#f3d39d')+rect(17,16,187,64,'#f7dfad')
  s+=person(63,51,1,1)+person(144,47,-1,0)+path('M65 60h54m-46 0v17m39-17v17',P,2)+rect(110,10,3,75,'#9b7e76')+'</g>'
  s+=path('M154 190l225-27 16 9-225 28z',P,1,'#786172')+plant(384,171)+plant( ninety:=89,166)
  s+=path('M61 198q173 15 350-10','#cdc3b0',1)
 return s+'</svg>'
