import sys,cv2,prep,resource
for n in sys.argv[1:]: prep.Sam(cv2.imread(f'u/{n}.jpg'),n); print(n,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,flush=True)
