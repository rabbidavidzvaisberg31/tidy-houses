import sys;from PIL import Image
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);I=[Image.open(f).convert('RGB') for f in sys.argv[4:]];I=[i.resize((w,int(i.height*w/i.width))) for i in I];h=I[0].height;O=Image.new('RGB',(c*w,((len(I)+c-1)//c)*h))
for k,i in enumerate(I):O.paste(i,(k%c*w,k//c*h))
O.save(o)
