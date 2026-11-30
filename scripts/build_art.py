from pathlib import Path
from PIL import Image, ImageOps
import json
ROOT=Path(__file__).resolve().parents[1]
crops=json.loads("{\"dog\":[\"english/animal_cards\",753,369,0,28,240,320],\"cat\":[\"english/animal_cards\",753,369,242,32,237,287],\"elephant\":[\"english/animal_cards\",753,369,480,28,253,320],\"rabbit\":[\"english/animals\",800,244,330,15,100,215],\"lion\":[\"english/animals\",800,244,603,22,192,214],\"apple\":[\"english/food\",492,266,35,0,140,137],\"strawberry\":[\"english/food\",492,266,338,0,113,116],\"milk\":[\"english/food\",492,266,353,109,122,148],\"cake\":[\"english/food\",492,266,202,122,148,124],\"grape\":[\"english/objects\",666,359,451,12,181,176],\"book\":[\"english/objects\",666,359,48,190,232,161],\"pencil\":[\"english/objects\",666,359,290,188,155,145],\"ball\":[\"english/objects\",666,359,451,188,175,158],\"hat\":[\"english/clothes\",442,266,13,7,173,126],\"shirt\":[\"english/clothes\",442,266,215,4,210,151],\"shoes\":[\"english/clothes\",442,266,248,153,180,105],\"school\":[\"english/buildings\",456,147,0,0,252,140],\"house\":[\"english/buildings\",456,147,260,0,196,140],\"car\":[\"english/transport\",529,147,18,25,136,96],\"train\":[\"english/transport\",529,147,282,40,166,90],\"eye\":[\"science/body\",724,543,70,23,151,150],\"hand\":[\"science/body\",724,543,520,35,155,155],\"ear\":[\"science/body\",724,543,508,193,155,150],\"sleep\":[\"japanese/daily_routine\",775,462,514,250,255,205],\"write\":[\"japanese/daily_routine\",775,462,0,250,244,205],\"kick\":[\"japanese/daily_routine\",775,462,250,250,260,205],\"read\":[\"japanese/reading\"],\"run\":[\"english/sports\",800,174,249,0,220,174],\"swim\":[\"english/sports\",800,174,470,0,330,174],\"bag\":[\"english/school_supplies\",499,266,314,80,185,180],\"scissors\":[\"english/school_supplies\",499,266,208,84,118,142],\"umbrella\":[\"english/weather\",449,147,231,10,107,127],\"mountain\":[\"climb_mountain\"],\"bridge\":[\"cross_bridge\"],\"climb\":[\"climb_mountain\"],\"jump\":[\"jump_hurdle\"],\"banana\":[\"banana\"],\"rice ball\":[\"rice_ball\"],\"park\":[\"english/park\"],\"shop\":[\"english/shop\"]}")
out=ROOT/'images'/'derived'
out.mkdir(exist_ok=True)
for key, a in crops.items():
    if len(a)!=7: continue
    name,w,h,x,y,cw,ch=a
    with Image.open(ROOT/'images'/(name+'.jpg')) as im:
        im=ImageOps.exif_transpose(im).convert('RGB')
        sx,sy=im.width/w,im.height/h
        im=im.crop(tuple(round(v) for v in (x*sx,y*sy,(x+cw)*sx,(y+ch)*sy)))
        im.thumbnail((480,480),Image.Resampling.LANCZOS)
        filename=''.join(c if 'a'<=c<='z' else '_' for c in key)+'.jpg'
        im.save(out/filename,quality=82,optimize=True)
        print(filename,(out/filename).stat().st_size)
