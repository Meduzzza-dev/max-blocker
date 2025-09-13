import os, glob
for maxpath in glob.glob("Max*"):
    os.remove(maxpath)