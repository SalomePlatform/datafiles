
# Generated python file of Graph GraphAdd

from SuperV import *

# Graph creation of GraphAdd
def DefGraphAdd() :
    GraphAdd = Graph( 'GraphAdd' )
    GraphAdd.SetName( 'GraphAdd' )
    GraphAdd.SetAuthor( '' )
    GraphAdd.SetComment( '' )
    GraphAdd.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    Add = GraphAdd.FNode( 'AddComponent' , 'AddComponent' , 'Add' )
    Add.SetName( 'Add' )
    Add.SetAuthor( '' )
    Add.SetContainer( 'localhost/FactoryServer' )
    Add.SetComment( 'Add from AddComponent' )
    Add.Coords( 55 , 61 )
    IAddx = Add.GetInPort( 'x' )
    IAddy = Add.GetInPort( 'y' )
    IAddGate = Add.GetInPort( 'Gate' )
    OAddFuncValue = Add.GetOutPort( 'FuncValue' )
    OAddz = Add.GetOutPort( 'z' )
    OAddGate = Add.GetOutPort( 'Gate' )
    
    # Input Ports of the graph
    #IAddx = Add.GetInPort( 'x' )
    #IAddy = Add.GetInPort( 'y' )
    
    # Output Ports of the graph
    #OAddFuncValue = Add.GetOutPort( 'FuncValue' )
    #OAddz = Add.GetOutPort( 'z' )
    return GraphAdd


GraphAdd = DefGraphAdd()
