
# Generated python file of Graph GraphWrongContainerOrComponent

from SuperV import *

# Graph creation of GraphWrongContainerOrComponent
def DefGraphWrongContainerOrComponent() :
    GraphWrongContainerOrComponent = Graph( 'GraphWrongContainerOrComponent' )
    GraphWrongContainerOrComponent.SetName( 'GraphWrongContainerOrComponent' )
    GraphWrongContainerOrComponent.SetAuthor( 'JR' )
    GraphWrongContainerOrComponent.SetComment( '' )
    GraphWrongContainerOrComponent.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    Add = GraphWrongContainerOrComponent.FNode( 'AddComponent' , 'AddComponent' , 'Add' )
    Add.SetName( 'Add' )
    Add.SetAuthor( '' )
    Add.SetContainer( 'FactoryServer' )
    Add.SetComment( 'Add from AddComponent' )
    Add.Coords( 99 , 304 )
    IAddx = Add.GetInPort( 'x' )
    IAddy = Add.GetInPort( 'y' )
    IAddGate = Add.GetInPort( 'Gate' )
    OAddFuncValue = Add.GetOutPort( 'FuncValue' )
    OAddz = Add.GetOutPort( 'z' )
    OAddGate = Add.GetOutPort( 'Gate' )
    
    Sub = GraphWrongContainerOrComponent.FNode( 'SubComponent' , 'SubComponent' , 'Sub' )
    Sub.SetName( 'Sub' )
    Sub.SetAuthor( '' )
    Sub.SetContainer( 'FactoryServer' )
    Sub.SetComment( 'Sub from SubComponent' )
    Sub.Coords( 98 , 59 )
    ISubx = Sub.GetInPort( 'x' )
    ISuby = Sub.GetInPort( 'y' )
    ISubGate = Sub.GetInPort( 'Gate' )
    OSubz = Sub.GetOutPort( 'z' )
    OSubGate = Sub.GetOutPort( 'Gate' )
    
    # Input datas
    IAddx.Input( 3 )
    IAddy.Input( 4.5 )
    ISubx.Input( 1.5 )
    ISuby.Input( 0 )
    
    # Output Ports of the graph
    #OAddFuncValue = Add.GetOutPort( 'FuncValue' )
    #OAddz = Add.GetOutPort( 'z' )
    #OSubz = Sub.GetOutPort( 'z' )
    return GraphWrongContainerOrComponent


GraphWrongContainerOrComponent = DefGraphWrongContainerOrComponent()
