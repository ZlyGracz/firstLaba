import numpy as np
import math
from PIL import Image
def line(img_mat, x0, x1, y0, y1, color):
    xchange = False
    if (abs(x0-x1) < abs(y0 - y1)):
         x0, y0 = y0, x0
         x1, y1 = y1, x1
         xchange = True
    if (x0>x1):
            x0, x1 = x1, x0
            y0,y1 = y1,y0
    y = y0
    dy =abs(y1 - y0)
    derror = 0
    newy=1 if y1>y0 else -1
    for x in range(x0,x1):
        t = (x-x0) / (x1 - x0)
        y = round((1.0 - t)*y0+t*y1)
        if xchange:
            img_mat[y,x] = color
        else: img_mat[x,y] = color
        derror+=y
        if(derror>(x1-x0)):
             derror-=2*(x1-x0)
             y+=newy
count = 0
v = []
f = []
file = open('model_1.obj')
for s in file:
    sp=s.split()
    if sp[0] == 'v':
        v1 = []
        v1.append(float(sp[1]))
        v1.append(float(sp[2]))
        v1.append(float(sp[3]))
        v.append(v1)
        v1.clear
    if sp[0] == 'f':
        f1 = []
        spsp=sp[1].split('/')
        f1.append(int(spsp[0]))
        spsp1=sp[2].split('/')
        f1.append(int(spsp1[0]))
        spsp2=sp[3].split('/')
        f1.append(int(spsp2[0]))
        f.append(f1)
        f1.clear
        count+=1
img = np.zeros((1000, 1000, 3), dtype= np.uint8)
for i in range(count):
    x0 = int(v[f[i][0]-1][0]*5000 - 500)
    y0 = int(v[f[i][0]-1][1]*5000 - 500)
    x1 = int(v[f[i][1]-1][0]*5000 - 500)
    y1 = int(v[f[i][1]-1][1]*5000 - 500)
    x2 = int(v[f[i][2]-1][0]*5000 - 500)
    y2 = int(v[f[i][2]-1][1]*5000 - 500)
    line(img, x0,x1,y0,y1, 255)
    line(img, x1,x2,y1,y2, 255)
    line(img, x2,x0,y2,y0, 255)
img1 = Image.fromarray(img, mode='RGB')
img2 = img1.rotate(90)
img2.save('URA.png')
