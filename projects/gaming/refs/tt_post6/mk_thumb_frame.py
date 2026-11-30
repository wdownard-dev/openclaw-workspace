from PIL import Image, ImageFilter, ImageEnhance
B="/home/williamdownard/.openclaw/workspace/projects/gaming"
src=Image.open(B+"/refs/tt_post6/ck/r_10.1.png").convert("RGB")
R=src.crop((0,560,576,1024))           # clean lower region (no creator captions)
bg=R.crop((180,20,420,60)).resize((1080,1920),Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))
bg=ImageEnhance.Brightness(bg).enhance(0.85)
fg=R.crop((50,0,526,464)); fw=1080; fh=round(fg.height*fw/fg.width)
fg=fg.resize((fw,fh),Image.LANCZOS)
y0=380
from PIL import ImageDraw
mask=Image.new("L",(fw,fh),255); md=ImageDraw.Draw(mask)
for i in range(240):
    md.line([(0,i),(fw,i)],fill=int(255*(i/240)**1.3))
for i in range(160):
    md.line([(0,fh-1-i),(fw,fh-1-i)],fill=int(255*(i/160)**1.3))
bg.paste(fg,(0,y0),mask)
bg.save(B+"/work/thumbs/_frame_dalekjd_tank.png")
print(fh, y0+fh)
