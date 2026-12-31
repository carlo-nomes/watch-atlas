# All numbers are in spec.yaml. This case has no lugs: the builder asks for them, so the four small blocks inside the case are left out here.
import sys,os;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'..','..','tools','builder'))
from watch import *
parts=[p for p in make(__file__) if not(40<abs(p.at[0])<60 and 25<abs(p.at[1])<50)]
if __name__=='__main__':finish(__file__,parts)
