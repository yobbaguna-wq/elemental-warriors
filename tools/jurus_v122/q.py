import sys,json;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ukur import *
S=json.loads(sys.argv[1]);nb,nr,ns=map(int,sys.argv[2].split(','))
R=jalan([(h,m,d,int(sys.argv[3]),nb,nr,ns) for h,m,d in S])
cetak(R)
