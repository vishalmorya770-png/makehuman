"""python make_endcard.py PROJECT_DIR -> captions/endcard.png (1080x1920 RGBA Subscribe end card, Mukta font in PROJECT/fonts)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
P = sys.argv[1]; F = os.path.join(P, 'fonts', 'Mukta-ExtraBold.ttf'); W, H = 1080, 1920
f = lambda s: ImageFont.truetype(F, s, layout_engine=ImageFont.Layout.RAQM)
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((90, 560, 990, 1170), 60, fill=(20, 22, 30, 200))
d.text((W // 2, 680), 'वीडियो पसंद आया?', font=f(84), fill='white', anchor='mm')
d.rounded_rectangle((200, 790, 880, 950), 80, fill=(230, 33, 23, 255))
bx, by = 300, 870                                   # bell icon
d.pieslice((bx - 38, by - 50, bx + 38, by + 26), 180, 360, fill='white'); d.rectangle((bx - 38, by - 12, bx + 38, by + 22), fill='white')
d.rounded_rectangle((bx - 50, by + 16, bx + 50, by + 30), 7, fill='white'); d.ellipse((bx - 12, by + 28, bx + 12, by + 48), fill='white')
d.text((590, 868), 'SUBSCRIBE', font=f(86), fill='white', anchor='mm')
d.text((W // 2, 1060), 'कमेंट में अपने सुझाव बताएँ', font=f(64), fill=(255, 212, 59, 255), anchor='mm')
os.makedirs(os.path.join(P, 'captions'), exist_ok=True); im.save(os.path.join(P, 'captions', 'endcard.png')); print('endcard ok')
