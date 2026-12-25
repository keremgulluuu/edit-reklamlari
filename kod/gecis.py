# geçişlerin etrafındaki kareleri satır satır dizer. python kod/gecis.py klasor cikti.jpg kare...
import sys,cv2,numpy as np
k,o,*F=sys.argv[1:]; D=[-8,-4,-1,1,3,5,8,12,18]; R=[]
for f in map(int,F):
    r=[]
    for d in D:
        im=cv2.imread(f'{k}/{f+d:05d}.jpg'); im=np.zeros((432,768,3),np.uint8) if im is None else im; im=cv2.resize(im,(300,169),interpolation=cv2.INTER_AREA); cv2.putText(im,str(f+d),(4,14),0,.45,(0,0,0),3); cv2.putText(im,str(f+d),(4,14),0,.45,(0,255,255),1); r.append(cv2.copyMakeBorder(im,1,1,1,1,cv2.BORDER_CONSTANT))
    R.append(np.hstack(r))
cv2.imwrite(o,np.vstack(R),[1,88])
