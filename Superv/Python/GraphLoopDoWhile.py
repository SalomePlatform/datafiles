
# Generated python file of Graph GraphLoopDoWhile

from SuperV import *

# Graph creation of GraphLoopDoWhile
def DefGraphLoopDoWhile() :
    GraphLoopDoWhile = Graph( 'GraphLoopDoWhile' )
    GraphLoopDoWhile.SetName( 'GraphLoopDoWhile' )
    GraphLoopDoWhile.SetAuthor( 'JR' )
    GraphLoopDoWhile.SetComment( '' )
    GraphLoopDoWhile.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    # Creation of Loop Nodes
    PyLoop = []
    PyMoreLoop = []
    PyMoreLoop.append( '' )
    PyNextLoop = []
    PyNextLoop.append( 'def LoopWhileNext(Index,Max) :   ' )
    PyNextLoop.append( '	Index = Index + 1   ' )
    PyNextLoop.append( '	return Index,Max   ' )
    PyNextLoop.append( '' )
    Loop,EndLoop = GraphLoopDoWhile.LNode( '' , PyLoop , '' , PyMoreLoop , 'LoopWhileNext' , PyNextLoop )
    EndLoop.SetName( 'EndLoop' )
    EndLoop.SetAuthor( '' )
    EndLoop.SetComment( 'Compute Node' )
    EndLoop.Coords( 414 , 232 )
    PyEndLoop = []
    PyEndLoop.append( 'import time    ' )
    PyEndLoop.append( 'def DoWhile(DoLoop,Index,Max) :   ' )
    PyEndLoop.append( '	print 'DoWhile',DoLoop,Index,Max ' )
    PyEndLoop.append( '	time.sleep(2)     ' )
    PyEndLoop.append( '	if Index == Max :     ' )
    PyEndLoop.append( '		DoLoop = 0     ' )
    PyEndLoop.append( '	else :     ' )
    PyEndLoop.append( '		DoLoop = 1     ' )
    PyEndLoop.append( '	print 'DoWhile',DoLoop,Index,Max ' )
    PyEndLoop.append( '	return DoLoop,Index,Max     ' )
    EndLoop.SetPyFunction( 'DoWhile' , PyEndLoop )
    ILoopDoLoop = Loop.GetInPort( 'DoLoop' )
    ILoopIndex = Loop.InPort( 'Index' , 'long' )
    ILoopMax = Loop.InPort( 'Max' , 'long' )
    ILoopGate = Loop.GetInPort( 'Gate' )
    OLoopDoLoop = Loop.GetOutPort( 'DoLoop' )
    OLoopIndex = Loop.GetOutPort( 'Index' )
    OLoopMax = Loop.GetOutPort( 'Max' )
    IEndLoopDoLoop = EndLoop.GetInPort( 'DoLoop' )
    IEndLoopIndex = EndLoop.GetInPort( 'Index' )
    IEndLoopMax = EndLoop.GetInPort( 'Max' )
    IEndLoopGate = EndLoop.GetInPort( 'Gate' )
    OEndLoopDoLoop = EndLoop.GetOutPort( 'DoLoop' )
    OEndLoopIndex = EndLoop.GetOutPort( 'Index' )
    OEndLoopMax = EndLoop.GetOutPort( 'Max' )
    Loop.SetName( 'Loop' )
    Loop.SetAuthor( '' )
    Loop.SetComment( 'Compute Node' )
    Loop.Coords( 105 , 226 )
    
    # Creation of Links
    LLoopIndexEndLoopIndex = GraphLoopDoWhile.Link( OLoopIndex , IEndLoopIndex )
    
    LLoopMaxEndLoopMax = GraphLoopDoWhile.Link( OLoopMax , IEndLoopMax )
    
    # Input datas
    ILoopIndex.Input( 5 )
    ILoopMax.Input( 10 )
    
    # Output Ports of the graph
    #OEndLoopIndex = EndLoop.GetOutPort( 'Index' )
    #OEndLoopMax = EndLoop.GetOutPort( 'Max' )
    return GraphLoopDoWhile


GraphLoopDoWhile = DefGraphLoopDoWhile()
