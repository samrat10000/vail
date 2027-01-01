dress(0);pose(0)
change(**{'Front curls':0,'Headphones':0,'Bag':0,'Glasses':0})
for i in (4,5):
 change(Jaw=i)
 assert S.objects['Body'].data.shape_keys.key_blocks[i-1].value>.99
 view('chin'+str(i),0,0,15,1.265,406,292,(0,0,4.31),7)
for style,hairID in [('Long',3),('Bun',1)]:
 dress(0);change(**{'Hair style':hairID})
 for i in range(8):
  view(style+str(i),-45*i,5,19,6.48,338,520,(0,0,2.90),6)
for i,(n,ang,el) in enumerate([('high',-145,44),('back',179,4),('loose',-22,6),('clean',-22,6)]):
 change(**{'Hair style':1 if i==3 else 3,'Front curls':int(i!=3),'Headphones':int(i>1),'Glasses':int(i>1)})
 view(n,ang,el,15,4.14,460,500,(0,.1,4.006),8)
print('PASS saved wardrobe, curved chin and turnarounds')

dress(0)
for i,k in enumerate((0,2,3,4)):
 pose(k);view('pose'+str(i),-32,6,18,6.76,360,540,(0,0,2.92),7)
pose(0)
for i in range(3):
 change(**{'Front curls':0,'Headphones':0,'Glasses':0,'Hair style':i+1})
 view('style'+str(i),-118,8,16,4.31,400,480,(0,.15,4.04),6)
dress(0)
view('face',-10,3,13,2.54,580,600,(0,0,4.81),10)
