
# Generated python file of Graph GraphGOTOMemory

from SuperV import *

# Graph creation of GraphGOTOMemory
def DefGraphGOTOMemory() :
    GraphGOTOMemory = Graph( 'GraphGOTOMemory' )
    GraphGOTOMemory.SetName( 'GraphGOTOMemory' )
    GraphGOTOMemory.SetAuthor( 'JR' )
    GraphGOTOMemory.SetComment( 'To study memory leaks' )
    GraphGOTOMemory.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    # Creation of InLine Nodes
    PyInLine = []
    InLine = GraphGOTOMemory.INode( '' , PyInLine )
    InLine.SetName( 'InLine' )
    InLine.SetAuthor( '' )
    InLine.SetComment( 'Compute Node' )
    InLine.Coords( 74 , 178 )
    IInLineGate = InLine.GetInPort( 'Gate' )
    OInLineGate = InLine.GetOutPort( 'Gate' )
    
    # Creation of GOTO Nodes
    PyGoTo = []
    GoTo = GraphGOTOMemory.GNode( '' , PyGoTo , 'InLine' )
    GoTo.SetName( 'GoTo' )
    GoTo.SetAuthor( '' )
    GoTo.SetComment( 'Compute Node' )
    GoTo.Coords( 533 , 218 )
    IGoToGate = GoTo.GetInPort( 'Gate' )
    OGoToGate = GoTo.GetOutPort( 'Gate' )
    
    # Creation of Links
    LInLineGateGoToGate = GraphGOTOMemory.Link( OInLineGate , IGoToGate )
    
    LGoToGateInLineGate = GraphGOTOMemory.Link( OGoToGate , IInLineGate )
    LGoToGateInLineGate.AddCoord( 1 , 69 , 420 )
    LGoToGateInLineGate.AddCoord( 2 , 700 , 420 )
    
    # Output Ports of the graph
    return GraphGOTOMemory


GraphGOTOMemory = DefGraphGOTOMemory()

GraphGOTOMemory.Run()
GraphGOTOMemory.DoneW()
GraphGOTOMemory.State()
GraphGOTOMemory.PrintPorts()
