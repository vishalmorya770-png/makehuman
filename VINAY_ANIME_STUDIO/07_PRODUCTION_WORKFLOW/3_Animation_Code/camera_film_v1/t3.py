import strips,cv2,numpy as np
s=strips.strip('p1',[("DON'T LET",.3),("HIM SEE YOU.",1.3)],3.); q=strips.strip('stn',[("DO NOT TRUST",.3),("THE PHOTOGRAPH.",1.3)],3.)
cv2.imwrite('a.jpg',np.vstack([np.hstack([cv2.resize(x(t,3),(960,540)) for t in (.9,2.8)]) for x in (s,q)]))
