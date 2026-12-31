# All numbers are in spec.yaml.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
parts=make(__file__)
if __name__=='__main__':finish(__file__,parts)
