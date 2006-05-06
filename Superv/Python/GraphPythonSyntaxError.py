
# Generated python file of Graph aNewDataFlow_2

from SuperV import *

# Graph creation of aNewDataFlow_2
def DefaNewDataFlow_2() :
    aNewDataFlow_2 = Graph( 'aNewDataFlow_2' )
    aNewDataFlow_2.SetName( 'aNewDataFlow_2' )
    aNewDataFlow_2.SetAuthor( '' )
    aNewDataFlow_2.SetComment( '' )
    aNewDataFlow_2.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    # Creation of InLine Nodes
    PyErrorNode = []
    PyErrorNode.append( 'def ErrorNode(a,b) ' )
    PyErrorNode.append( '  return a&b ' )
    ErrorNode = aNewDataFlow_2.INode( 'ErrorNode' , PyErrorNode )
    ErrorNode.SetName( 'ErrorNode' )
    ErrorNode.SetAuthor( '' )
    ErrorNode.SetComment( 'Compute Node' )
    ErrorNode.Coords( 0 , 0 )
    IErrorNodea = ErrorNode.InPort( 'a' , 'boolean' )
    IErrorNodeb = ErrorNode.InPort( 'b' , 'boolean' )
    IErrorNodeGate = ErrorNode.GetInPort( 'Gate' )
    OErrorNodec = ErrorNode.OutPort( 'c' , 'boolean' )
    OErrorNodeGate = ErrorNode.GetOutPort( 'Gate' )
    
    # Input datas
    IErrorNodea.Input( 1 )
    IErrorNodeb.Input( 0 )
    
    # Output Ports of the graph
    #OErrorNodec = ErrorNode.GetOutPort( 'c' )
    return aNewDataFlow_2


aNewDataFlow_2 = DefaNewDataFlow_2()
