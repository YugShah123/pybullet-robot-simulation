import pybullet as py
import pybullet_data
import time
py.connect(py.GUI)
py.setAdditionalSearchPath(pybullet_data.getDataPath())
py.loadURDF("plane.urdf")
py.loadURDF("r2d2.urdf")
py.loadURDF("r2d2.urdf", [2,0,0])
py.setGravity(0, 0, -9.8)
for i in range(1000):
    py.stepSimulation()
    time.sleep(1. / 240.)