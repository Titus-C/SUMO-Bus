import os
import sys
import random

if 'SUMO_HOME' in os.environ:
    tools = os.path.join(os.environ['SUMO_HOME'], 'tools')
    sys.path.append(tools)
else:
    sys.exit("Please declare environment variable 'SUMO_HOME'")

import traci

Sumo_config = [
    'sumo-gui', 
    '-c', 'bus.sumocfg'
    # ,'--step-length', '0.05'
    ,'--delay', '200'
    # ,'--lateral-resolution', '0.1'
]

traci.start(Sumo_config)

step = 0

def addPerson(pid, startEdgeID, destinationEdgeID):
    walkingRoute = traci.simulation.findIntermodalRoute(fromEdge=startEdgeID, toEdge=destinationEdgeID, modes="public")
    print(f"{pid} route: {walkingRoute}")
    traci.person.add(personID=pid, edgeID = startEdgeID, pos = 0)
    for stage in walkingRoute:
        traci.person.appendStage(pid, stage)

def randomEdges(edgeIDs):
    startEdgeID = random.choice(edgeIDs)
    startEdgeIndex = edgeIDs.index(startEdgeID)
    edgeIDs.pop(startEdgeIndex)
    destinationEdgeID = random.choice(edgeIDs)
    return startEdgeID, destinationEdgeID

def displayStats():
    perIDlist = traci.person.getIDList()
    perCount = traci.person.getIDCount()
    drivingCount = 0
    walkingCount = 0

    for pid in perIDlist:
        pNstage = traci.person.getStage(pid).type
        if pNstage == 3:
            drivingCount += 1
        if pNstage == 2:
            walkingCount += 1

        pRoute = traci.person.getEdges(pid)
        # print("ID: ", pid, "Next Stage: ", pNstage)
        # print("Edges: ", pRoute)
    print("Total: ", perCount, "Driving: ", drivingCount, "Walking: ", walkingCount)

while traci.simulation.getMinExpectedNumber() > 0:
    traci.simulationStep()
    step += 1
    print("Step: ", step)

    pid = "p"+ str(step)
    edgeIDs = traci.edge.getIDList()
    normalEdgeIDs = [e for e in edgeIDs if not e.startswith(":")]
    startEdgeID, destinationEdgeID = randomEdges(normalEdgeIDs)

    if step%2 == 0:
    #     walkingRoute = traci.simulation.findIntermodalRoute(fromEdge=startEdgeID, toEdge="A0A1", modes="")
    #     print(walkingRoute[0])
    #     print(walkingRoute[0].edges)

    #     traci.person.add(personID=pid, edgeID = startEdgeID, pos = 0)
    #     traci.person.appendWalkingStage(pid, edges=walkingRoute[0].edges , arrivalPos=7.0)
    #     # traci.person.appendWalkingStage(pid, edges=[eID, "A0A1"], arrivalPos=7.0)
    #     traci.person.appendDrivingStage(pid, "C3D3", 2, "bs_12")
    #     traci.person.appendWalkingStage(pid, "C3D3", 5.00)
    # else:

        addPerson(pid, startEdgeID, destinationEdgeID) 

        # walkingRoute = traci.simulation.findIntermodalRoute(fromEdge="start_J0", toEdge="end_D3", modes="public")
        # print(f"{pid} route: {walkingRoute}")
        # traci.person.add(personID=pid, edgeID = "start_J0", pos=0)
        # for stage in walkingRoute:
        #     traci.person.appendStage(pid, stage)
        

    displayStats()

traci.close()