import os, zlib, struct, math, hashlib
W=H=1024
paper=(247,241,222); ink=(20,25,28); navy=(20,40,58); red=(173,45,38); gray=(90,90,82)
pix=bytearray(bytes(paper)*(W*H))
def rect(x,y,w,h,c):
 x=max(0,int(x)); y=max(0,int(y)); x2=min(W,x+int(w)); y2=min(H,y+int(h))
 for yy in range(y,y2): pix[(yy*W+x)*3:(yy*W+x2)*3]=bytes(c)*(x2-x)
def dot(x,y,r,c):
 for yy in range(max(0,y-r),min(H,y+r+1)):
  for xx in range(max(0,x-r),min(W,x+r+1)):
   if (xx-x)**2+(yy-y)**2<=r*r: pix[(yy*W+xx)*3:(yy*W+xx)*3+3]=bytes(c)
G={'A':['01110','10001','10001','11111','10001','10001','10001'],'B':['11110','10001','11110','10001','10001','10001','11110'],'C':['01111','10000','10000','10000','10000','10000','01111'],'D':['11110','10001','10001','10001','10001','10001','11110'],'E':['11111','10000','10000','11110','10000','10000','11111'],'F':['11111','10000','10000','11110','10000','10000','10000'],'G':['01111','10000','10000','10111','10001','10001','01111'],'H':['10001','10001','10001','11111','10001','10001','10001'],'I':['11111','00100','00100','00100','00100','00100','11111'],'J':['00111','00010','00010','00010','10010','10010','01100'],'K':['10001','10010','10100','11000','10100','10010','10001'],'L':['10000','10000','10000','10000','10000','10000','11111'],'M':['10001','11011','10101','10101','10001','10001','10001'],'N':['10001','11001','10101','10011','10001','10001','10001'],'O':['01110','10001','10001','10001','10001','10001','01110'],'P':['11110','10001','10001','11110','10000','10000','10000'],'Q':['01110','10001','10001','10001','10101','10010','01101'],'R':['11110','10001','10001','11110','10100','10010','10001'],'S':['01111','10000','10000','01110','00001','00001','11110'],'T':['11111','00100','00100','00100','00100','00100','00100'],'U':['10001','10001','10001','10001','10001','10001','01110'],'V':['10001','10001','10001','10001','10001','01010','00100'],'W':['10001','10001','10001','10101','10101','11011','10001'],'X':['10001','10001','01010','00100','01010','10001','10001'],'Y':['10001','10001','01010','00100','00100','00100','00100'],'Z':['11111','00001','00010','00100','01000','10000','11111']}
for digit, rows in enumerate([
'01110 10001 10011 10101 11001 10001 01110',
'00100 01100 00100 00100 00100 00100 01110',
'01110 10001 00001 00010 00100 01000 11111',
'11110 00001 00001 01110 00001 00001 11110',
'00010 00110 01010 10010 11111 00010 00010',
'11111 10000 10000 11110 00001 00001 11110',
'01110 10000 10000 11110 10001 10001 01110',
'11111 00001 00010 00100 01000 01000 01000',
'01110 10001 10001 01110 10001 10001 01110',
'01110 10001 10001 01111 00001 00001 01110']): G[str(digit)]=rows.split()
for ch, rows in {'-':'00000 00000 00000 11111 00000 00000 00000', '.':'00000 00000 00000 00000 00000 00110 00110', ',':'00000 00000 00000 00000 00110 00100 01000', ':':'00000 00100 00100 00000 00100 00100 00000', '+':'00000 00100 00100 11111 00100 00100 00000', '%':'11001 11010 00010 00100 01000 01011 10011', '/':'00001 00010 00010 00100 01000 01000 10000', '|':'00100 00100 00100 00100 00100 00100 00100', '=':'00000 11111 00000 11111 00000 00000 00000', '(':'00010 00100 01000 01000 01000 00100 00010', ')':'01000 00100 00010 00010 00010 00100 01000'}.items(): G[ch]=rows.split()
def text_width(s, scale): return sum(32 <= ord(ch) <= 126 for ch in s)*6*scale
def glyph(ch):
 if ch.upper() in G:return G[ch.upper()]
 return ['00000']*7
def text(x,y,s,scale=2,c=ink,maxw=1004):
 x0=x; cw=6*scale
 for ch in s:
  if ch=='\n': y+=8*scale;x=x0;continue
  if maxw and x+cw>x0+maxw: y+=8*scale;x=x0
  g=glyph(ch)
  for j,row in enumerate(g):
   for i,v in enumerate(row):
    if v=='1': rect(x+i*scale,y+j*scale,scale,scale,c)
  x+=cw
 return y+7*scale
def wrap(s,n,scale=1):
 n=n//(6*scale)
 out=[]; line=''
 for w in s.split():
  if len(line)+len(w)+1>n: out.append(line);line=w
  else: line=(line+' '+w).strip()
 if line:out.append(line)
 return out
def para(x,y,s,n,sc=2,c=ink,leading=10):
 for l in wrap(s,n,sc): text(x,y,l,sc,c,n); y+=leading*sc
 return y
rect(0,0,W,H,paper); rect(0,0,W,34,navy); text(18,9,'THE WORLD IN ONE DAY',2,(255,255,255)); text(560,9,'38 STORIES NINE REGIONS THURSDAY 26 NOVEMBER 2026',1,(255,255,255))
masthead_scale=976//text_width('Thursday 26 November 2026',1)
text(24,48,'Thursday 26 November ',masthead_scale,ink,976)
text(24+text_width('Thursday 26 November ',masthead_scale),48,'2026',masthead_scale,red,976)
para(26,104,'A storm grounds Macys 100th parade. EU leaders deadlock. Gulf war hits Kuwait. Congo Ebola cases pass 12,000.',972,1,red,10)
rect(0,130,1024,66,navy)
nums=[('1M+','US customers without power'),('2','Italian technicians killed in Kuwait'),('EUR 1.6T','EU budget left unagreed'),('12,021','Ebola cases in DR Congo'),('31','Dead in Giza tanker fire'),('3.25%','Bank of Korea new rate')]
for i,(n,caption) in enumerate(nums):
 x=i*171+7; text(x,140,n,3,(255,255,255),157); para(x,170,caption,157,1,(255,255,255),9)
region='EUROPE 10 | M EAST 7 | N AMERICA 6 | AFRICA 5 | E ASIA 3 | SE ASIA 3 | LAT AMERICA 2 | S ASIA 1 | OCEANIA 1'
assert text_width(region,1)<=1004
rect(0,200,1024,27,red); text(10,210,region,1,(255,255,255),1004)
text(20,239,'THE DAY IN UTC',2,navy,984)
events=[('11:55','Iran tankers hit mines'),('14:02','Russian strikes Ukraine'),('15:45','Gaza talks Cairo'),('16:13','Kurdish protests Iraq'),('17:35','NATO AWACS Poland'),('18:07','Bissau vote 2028'),('19:21','Houthi Jazan refinery')]
for row, group in enumerate((events[:4],events[4:])):
 x=20
 for time,label in group:
  text(x,265+row*13,time,1,red,984); x+=text_width(time+' ',1)
  text(x,265+row*13,label+' | ',1,ink,984); x+=text_width(label+' | ',1)
heroes=[('1','NEW YORK N AMERICA WEATHER CONFIRMED','Storm grounds Macys 100th parade on Thanksgiving','Thursdays parade is called off for the first time in its history, moved to Sat 28 Nov over gusts forecast at 60 65 mph, as storms leave over a million without power.','BBC NPR'),('2','KUWAIT MIDDLE EAST WAR CONFIRMED','Drone attack kills two Italian technicians in Kuwait','Italy says Iranian-made drones hit an air-defence site; Iran denies a role. A Houthi projectile also hit Saudi Arabias Jazan refinery.','BBC Al Jazeera'),('3','BRUSSELS EUROPE EU SUMMIT OFFICIAL','EU leaders end 12-hour summit with no budget deal','No accord on the 1.6tn 2028 34 budget or a 45bn Ukraine loan; Spain De Cos picked to run the ECB.','Reuters Euronews')]
for i,(num,k,h,d,src) in enumerate(heroes):
 x=18+i*333; rect(x,300,312,3,red); text(x,312,num+' '+k,1,gray,312)
 sy=334; rect(x,sy,312,82,navy if i!=1 else (211,183,133))
 if i==0:
  for dx,height in [(25,36),(90,52),(153,29)]: rect(x+dx,sy+82-height,44,height,(65,79,89))
  dot(x+247,sy+28,17,red)
  for dx in range(8,300,23):
   for step in range(8): rect(x+dx+step,sy+5+step*2,1,2,(160,180,191))
 elif i==1:
  for dx in (20,70,120): rect(x+dx,sy+35,32,40,navy)
  rect(x+183,sy+19,28,7,ink)
  for dx in (179,215):
   for dy in (15,30): dot(x+dx,sy+dy,3,ink)
  for angle in range(8):
   for r in range(18): dot(x+267+round(r*math.cos(angle*math.pi/4)),sy+50+round(r*math.sin(angle*math.pi/4)),1,red)
 else:
  gold=(220,183,65)
  for angle in range(12):
   cx=x+100+round(32*math.cos(angle*math.pi/6)); cy=sy+41+round(30*math.sin(angle*math.pi/6))
   rect(cx-3,cy,7,1,gold); rect(cx,cy-3,1,7,gold)
  rect(x+198,sy+19,4,44,gold); rect(x+198,sy+19,29,4,gold); rect(x+198,sy+59,29,4,gold)
  for dy in (34,45): rect(x+188,sy+dy,34,3,gold)
 para(x,427,k,312,1,gray,9); para(x,451,h,312,2,ink,9)
 para(x,514,d,312,1,ink,9); text(x,595,'Sources: '+src,1,gray,312)
secondary=[('KYIV','OFFICIAL','Russian missiles hit a Kyiv shopping centre','7 wounded; 113 drones fired overnight.'),('EASTERN DR CONGO','OFFICIAL','Congos Ebola outbreak passes 12,000 cases','12,021 cases; fighting forces responders out.'),('FRANKFURT','OFFICIAL','Spains Hernandez de Cos picked to run ECB','Eurozone chooses him to succeed Lagarde.'),('SEOUL','OFFICIAL','Bank of Korea hikes its rate to 3.25%','5 2 vote; 2027 outlook lifted to 4.1%.'),('CAIRO GIZA','OFFICIAL','Egypt holds driver over tanker fire','31 dead; 26 hurt.'),('GAZA','REPORTED','Israel threatens to displace a million Gazans','Defence minister says unless Hamas disarms.'),('HORMUZ','CLAIM','Iran says 2 tankers hit mines off Oman','Blast logged near tanker west of Dubai.'),('BISSAU','OFFICIAL','Guinea-Bissau junta delays vote to 2028','December election scrapped after coup.'),('MUMBAI','OFFICIAL','India marks 18 years since 26/11 attacks','Tributes at Taj Hotel memorial.')]
for j,(place,status,h,d) in enumerate(secondary):
 x=18+(j%3)*333;y=615+(j//3)*76; text(x,y,str(j+4),2,red); text(x+len(str(j+4))*12+6,y,place+' '+status,1,gray); para(x,y+12,h,312,2,ink,8); para(x,y+50,d,312,1,gray,8)
text(20,852,'WHERE IT HAPPENED',2,navy,430)
# Coarse embedded continental landmask, 64 cols x 28 rows.
landmask=[
'0000000000000000000000000000000000000000000000000000000000000000',
'0000000011111110000001111111100000000000111111111111111111100000',
'0011111111111111111111111110000000000011111111111111111111111110',
'0011111111111111111111100000000001111111111111111111111111111111',
'0001111111111111111111101110000001111111111111111111111111111000',
'0000000011111111111111100000001111111111111111111111111111111000',
'0000000000111111111110000000001111111110111111111111111111100000',
'0000000000111111111110000000001111111011111000111111111111000000',
'0000000000111111111100000000011111111111111111111111110000000000',
'0000000000111111111000000000011111111111111111110000000000000000',
'0000000000011111100000000000011111111111100011110110000000000000',
'0000000000000001111000000000011111111111100011100110000000000000',
'0000000000000000011111111100011111111111000001000111111100000000',
'0000000000000000001111111100001111111110000000000111111110000000',
'0000000000000000001111111000001111111100000000000011111100000000',
'0000000000000000000111111000001111111101110000000000111111100000',
'0000000000000000000111110000000111111101100000000000111111110000',
'0000000000000000000011110000000011111000000000000000111111100000',
'0000000000000000000011100000000011110000000000000000011111100000',
'0000000000000000000011100000000000000000000000000000001111000110',
'0000000000000000000011000000000000000000000000000000000000000110',
'0000000000000000000011000000000000000000000000000000000000000000',
'0000000000000000000000000000000000000000000000000000000000000000',
'0000000000000000000000000000000000000000000000000000000000000000',
'0000000000000000000000000000000000000000000000000000000000000000',
'0000000000000000000000000000000000000000000000000000000000000000',
'0000000000000000000000000000000000000000000000000000000000000000',
'0000000000000000000000000000000000000000000000000000000000000000']
assert all(len(r)==64 for r in landmask) and len(landmask)==28
for gy in range(28):
 for gx in range(64):
  if landmask[gy][gx]=='1': rect(20+gx*6,882+gy*3,2,2,(120,138,130))
locations=[(-74,41),(48,29),(4,51),(30,50),(29,-2),(9,50),(127,38),(31,30),(34,31),(56,26),(-16,12),(73,19)]
pins=[]
for i,(lon,lat) in enumerate(locations,1):
 x=20+int((lon+180)/360*384); y=882+int((90-lat)/180*84)
 pins.append((x,y,i))
pins.sort()
placed_above=[]; placed_below=[]
for x,y,i in pins:
 dot(x,y,3,red)
 lx=x+3
 above=all(abs(lx-p)>13 for p in placed_above)
 if above:
  text(lx,y-7,str(i),1,navy,18); placed_above.append(lx)
 else:
  text(lx,y+4,str(i),1,navy,18); placed_below.append(lx)
text(430,838,'ALSO ON 26 NOVEMBER',2,navy,576)
more=['Bangkok: Blast and fire hit oil refinery, 9 hurt (AP)','Hong Kong: Wang Fuk Court fire anniversary, 168 dead (Euronews)','Jakarta: 13 die in flooded illegal gold mine (Euronews)','Pyongyang: Kim tours nuclear sites, vows wider arsenal (KCNA)','Warsaw: NATO sends AWACS over Poland (Euronews)','Baghdad: Kurds protest over oil and borders (Al Jazeera)','Naypyidaw: Myanmar rejects ICJ ruling (Reuters)','Miami: FedEx jet overruns runway (AP)','London: Andy Taylor dies at 65 (BBC)','Kyiv: Zelensky warns mass Russian strike (Al Jazeera)']
# Further dated stories from 26 November 2026, each distinct from the 12 above.
more += ['NFL: Bears beat Lions 39-35; Eagles 39-38 (NFL)','London: Guitarist Andy Taylor dies at 65 (BBC)','Washington: Kushner urges Israel to shift (AP)','Kyiv: Zelensky warns of a new mass strike (Al Jazeera)','Jerusalem: Judges urge dropping charges (AP)','London: UK net migration falls to 77,000 (ONS)','Paris: Depardieu faces trial for 2018 rape (AFP)','Paris: AFP hit by cyberattack (Al Jazeera)','Wellington: Luxon coalition one seat short (RNZ)','Buenos Aires: Money-printing ban passes (Al Jazeera)','Cairo: Qatar, Egypt discuss Gaza ceasefire (Al Jazeera)','Washington: Trump disputes GDP up to 4.3% (AP)','New York: Coonhound Rocker wins Dog Show (NBC)','Nairobi: Court halts Ebola quarantine (Reuters)','San Juan: Court cancels Luma contract (AP)','Washington: FCC clears SpaceX satellite plan (FCC)']
assert len(more)==26
also=list(enumerate(more,13))
assert [n for n,_ in also]==list(range(13,39))
for i,(number,story) in enumerate(also):
 x=430+(i//13)*290; y=862+(i%13)*10
 story=story.split(' (')[0].replace('Blast and fire hit oil refinery, 9 hurt','Refinery fire, 9 hurt').replace('Kim tours nuclear sites, vows wider arsenal','Kim tours nuclear sites').replace('Kurds protest over oil and borders','Kurds protest oil and borders').replace('Zelensky warns mass Russian strike','Zelensky warns of strike').replace('Hong Kong: Wang Fuk Court fire anniversary, 168 dead','Hong Kong: Fire anniversary, 168 dead').replace('Pyongyang: Kim tours nuclear sites, vows wider arsenal','Pyongyang: Kim tours nuclear sites').replace('Jakarta: 13 die in flooded illegal gold mine','Jakarta: Flooded gold mine kills 13')
 line=str(number)+' '+story
 assert text_width(line,1)<=282, line
 # Keep each entry on one line in the compact index.
 text(x,y,line,1,ink,282)
rect(0,996,1024,28,navy)
para(12,1000,'DATE CHECK: every story happened or was first reported Thu 26 Nov 2026. HOW SURE: OFFICIAL = government/court/agency, CONFIRMED = two or more outlets, REPORTED = one outlet, CLAIM = one side.',1000,1,(255,255,255),10)
def png(path):
 raw=b''.join(b'\0'+bytes(pix[y*W*3:(y+1)*W*3]) for y in range(H));
 def ch(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
 data=b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b'')
 open(path,'wb').write(data)
assert len({tuple(glyph(str(n))) for n in range(10)})==10
assert '1' in glyph('8')[0] and '1' in glyph('8')[6]
assert text_width('Thursday 26 November 2026',masthead_scale)<=976
print('self-checks: digits, masthead, all 26 story numbers PASS')
out=os.environ.get('MAKEFUN_OUTPUT_DIR') or os.environ.get('ENTRY_OUTPUT') or '/output'
try: os.makedirs(out,exist_ok=True); png(out+'/entry.png')
except OSError: out='./out'; os.makedirs(out,exist_ok=True); png(out+'/entry.png')
p=out+'/entry.png'; print('file_size',os.path.getsize(p),'sha256',hashlib.sha256(open(p,'rb').read()).hexdigest())
