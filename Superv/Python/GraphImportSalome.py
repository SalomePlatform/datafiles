
# Generated python file of Graph aNewDataFlow

from SuperV import *

# Graph creation of aNewDataFlow
def DefaNewDataFlow() :
    aNewDataFlow = Graph( 'aNewDataFlow' )
    aNewDataFlow.SetName( 'aNewDataFlow' )
    aNewDataFlow.SetAuthor( '' )
    aNewDataFlow.SetComment( '' )
    aNewDataFlow.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    # Creation of InLine Nodes
    PyVoidFunction = []
    PyVoidFunction.append( 'import salome ' )
    PyVoidFunction.append( 'def VoidFunction() : ' )
    PyVoidFunction.append( '	print 'VoidFunction()' ' )
    PyVoidFunction.append( '	return 'Done' ' )
    PyVoidFunction.append( '' )
    VoidFunction = aNewDataFlow.INode( 'VoidFunction' , PyVoidFunction )
    VoidFunction.SetName( 'VoidFunction' )
    VoidFunction.SetAuthor( '' )
    VoidFunction.SetComment( 'Compute Node' )
    VoidFunction.Coords( 60 , 58 )
    IVoidFunctionGate = VoidFunction.GetInPort( 'Gate' )
    OVoidFunctionDone = VoidFunction.OutPort( 'Done' , 'string' )
    OVoidFunctionGate = VoidFunction.GetOutPort( 'Gate' )
    
    # Output Ports of the graph
    #OVoidFunctionDone = VoidFunction.GetOutPort( 'Done' )
    return aNewDataFlow


aNewDataFlow = DefaNewDataFlow()
