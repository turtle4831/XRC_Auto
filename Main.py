
import time

import Controls
import Data
#import Shooter
import Utils



GameData = Data
Controls.start()

alliance = "red" #change string to blue for blue alliance


#shooterControl = Shooter.ShooterControl(alliance)

while True:
    start = time.time()
    data = Data.read()
    currentControls = Controls.getControls()
   
    yMovement = Utils.rescale_value(currentControls.LY, -128, 127, -1, 1)
    xMovement = Utils.rescale_value(currentControls.LX, -128, 127, -1, 1)
    Turn = Utils.rescale_value(currentControls.RX, -128, 127, -1, 1)
    print(f"Y: {yMovement}, X: {xMovement}, Turn: {Turn}")

    #ShooterControlUpdate = shooterControl.update(data.get("Shooter"),data.get("HoodAngle"),data.get("RobotPos"))

    turretLeftControl = 0
    turretRightControl = 0

   # if ShooterControlUpdate[0] >= 0: # type: ignore
        #turretRightControl = ShooterControlUpdate[0] 
   # else:
       # turretLeftControl = ShooterControlUpdate[0] 

   # HoodUp = 0
   # HoodDown = 0

  #  if ShooterControlUpdate[1] >= 0: # type: ignore
     #   HoodUp = ShooterControlUpdate[1] 
   # else:
     #   HoodDown = ShooterControlUpdate[1] 

    
    #Data.write(yMovement, xMovement, Turn,TurretLeft=turretLeftControl,turretRight=turretRightControl,HoodU=HoodUp,HoodD=HoodDown) # type: ignore
    time.sleep(max(1./60 - (time.time() - start), 0))

Controls.end()