import json


RobotStatePath = "C:\\tmp\\xRCsim\\myRobot.txt"
ControlsPath = "C:\\tmp\\xRCsim\\Controls.txt"

a=0
b=0
x=0
y=0
dpad_left=0
dpad_right=0
bumper_l=0
bumper_r=0
stop=0
restart=0
right_y=0
right_x=0
left_y=0
left_x=0
trigger_l=0
trigger_r=0

Robot = None
Controls = None

def read():

    RobotFile = open(RobotStatePath, 'rt', encoding='utf-8')
    try:
        Robot = json.load(RobotFile)
        RPos = Robot['myrobot'][1]['global pos']
        RVol = Robot['myrobot'][1]['velocity']
        RAngle = Robot['myrobot'][1]['global rot']
        RRotV = Robot['myrobot'][1]['rot velocity']
        HoodAngle = Robot['myrobot'][4]['local rot']
        Shooter = Robot['myrobot'][3]
    except json.JSONDecodeError:
        pass
    #robot 2 hang
    #robot 3 shooter
    #robot 4 shooter hood
    return {
        "RobotPos": RPos,
        "RobotVelocity":RVol,
        "RobotRotationalVelocity":RRotV,
        "HoodAngle":HoodAngle,
        "Shooter":Shooter
    }
   

   
  
def write(YMov=0, XMov=0, Turn=0, RevIn=0, TurF=0, In=0, Shoot=0, HoodU=0, HoodD=0, SlowTurn=0, Restart=0, Precision=0, TurretLeft=0, TurretRight=0):
    lines = [
        f"left_y={YMov}",
        f"left_x={XMov}",
        f"right_x={Turn}",
        f"a={RevIn}",
        f"b={TurF}",
        f"x={In}",
        f"y={Shoot}",
        "dpad_right=0",
        f"trigger_l={TurretLeft}",
        f"trigger_r={TurretRight}",
        f"dpad_up={HoodU}",
        f"dpad_down={HoodD}",
        f"bumper_l={SlowTurn}",
        f"restart={Restart}",
        f"precision={Precision}",
    ]
    with open(ControlsPath, "w", encoding="utf-8") as controls:
        controls.write("\n".join(lines))  
#cheat sheet
'''
a=0
b=0
x=0
y=0
dpad_left=0
dpad_right=0
bumper_l=0
bumper_r=0
stop=0
restart=0
right_y=0
right_x=0
left_y=0
left_x=0
trigger_l=0
trigger_r=0
'''