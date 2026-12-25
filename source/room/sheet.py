import sys;from PIL import Image,ImageDraw
ids=open(sys.argv[1]).read().strip().split(',');n=7;o=Image.new('RGB',(n*228,-(-len(ids)//n)*244),'white')
for i,k in enumerate(ids):
    m=Image.open(f'site/thumbs/{k}.jpg').convert('RGB').resize((224,224));o.paste(m,(i%n*228,i//n*244));ImageDraw.Draw(o).text((i%n*228+4,i//n*244+226),k,'black')
o.save(sys.argv[2])
