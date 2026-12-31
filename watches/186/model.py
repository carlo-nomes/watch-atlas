# All numbers are in spec.yaml.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools','builder'))
from watch import *
parts=make(__file__)
if __name__=='__main__':finish(__file__,parts)
