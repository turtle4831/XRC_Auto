import math
import numpy
import simple_pid


class ShooterControl:



    def __init__(self,alliance):
        self.distanceLookUpTable = {
            "distance": [0,0,0,0,0,0,0],
            "hoodAngle":[0,0,0,0,0,0,0]
            }
        
        self.shooterPid = simple_pid.PID(1,0,0)
        self.turretPid = simple_pid.PID(1,0,0,0)
        
        if(alliance == "red"):
            self.hubTargetLocation = (0,0,0)
        else:
            self.hubTargetLocation = (0,0,0)

        self.shooterPos = None
        pass

    def update(self,shooterPos,hoodPos,robotPos):
        self.shooterPos = shooterPos
        self.robotPos = robotPos

        #update pid loop
        self.shooterRotationPos = shooterPos[1]
        self.shooterPosition = shooterPos[0]

        turretError = self.getTurretError(self.shooterRotationPos,self.getLocalShooterToGlobalPose(robotPos,self.shooterPosition))#might need to change second shooter array inde
        turretPidOutput = self.turretPid(turretError)

        distanceFromHub = self.getDistanceFromHub(robotPos[0],self.shooterPosition)
        hoodInput = self.getInterpolatedResult(distanceFromHub)

        self.shooterPid.setpoint = hoodInput

        shooterPidOutput = self.shooterPid(hoodPos[0]) #might need to change this4

        return (turretPidOutput,shooterPidOutput)

        #return list of inputs

    def getInterpolatedResult(self,distance):
        return numpy.interp(distance,self.distanceLookUpTable.get("distance"),self.distanceLookUpTable.get("hoodAngle"))

    def getLocalShooterToGlobalPose(self,robotGlobalPose,ShooterPos):
        return (robotGlobalPose[0] + ShooterPos[0], robotGlobalPose[1] + ShooterPos[1],robotGlobalPose[2] + ShooterPos[2] )

    
    def getDistanceFromHub(self,robotGlobalPos,shooterLocalPos) -> float:
        #redo pow array to have 3 values for x,y, and z at [0,1,2] respectively
        # Calculate the distance between the shooter position and the hub target location
        shooterGlobalPos = self.getLocalShooterToGlobalPose(robotGlobalPos,shooterLocalPos)

        distanceFromHubFromRobot = math.sqrt((self.hubTargetLocation[0] - shooterGlobalPos[0]) ** 2 + (self.hubTargetLocation[1] - shooterGlobalPos[1]) ** 2)
        return distanceFromHubFromRobot
    
    def getTurretError(self, shooterRotation, shooterGlobalPos):
        hypoA = shooterGlobalPos[0] - self.hubTargetLocation[0]
        hypoB = self.hubTargetLocation[1] - shooterGlobalPos[1]
        hypo = math.hypot(hypoA,hypoB)

        angleNeeded = math.asin(hypoA/hypo)
        error = shooterRotation - angleNeeded
        return error

    

    
    


    