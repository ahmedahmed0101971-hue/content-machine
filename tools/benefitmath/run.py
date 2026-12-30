import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gen
gen.main(sys.argv[1:] or ["va", "va_ext", "vb", "vb2", "vc", "vc2", "vc_ext", "long1", "long2", "long3", "long4", "long5", "long6", "long7", "long9", "long8"])
