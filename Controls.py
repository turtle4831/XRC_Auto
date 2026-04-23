
from pydualsense import pydualsense

cancelRequest = False
ds = pydualsense()

def start():
    ds.init()
    
def getControls():
    return ds.state
    
def end():
    ds.close()