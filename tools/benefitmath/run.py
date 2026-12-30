import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gen
gen.main(sys.argv[1:] or ["va", "va_ext", "vb", "vb2", "vc", "vc2", "vc_ext"])
