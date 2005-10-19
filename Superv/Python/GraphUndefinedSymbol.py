
# Generated python file of Graph GraphUndefinedSymbol

from SuperV import *

# Graph creation of GraphUndefinedSymbol
def DefGraphUndefinedSymbol() :
    GraphUndefinedSymbol = Graph( 'GraphUndefinedSymbol' )
    GraphUndefinedSymbol.SetName( 'GraphUndefinedSymbol' )
    GraphUndefinedSymbol.SetAuthor( 'JR' )
    GraphUndefinedSymbol.SetComment( '' )
    GraphUndefinedSymbol.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    UndefinedSymbol = GraphUndefinedSymbol.FNode( 'UndefinedSymbolComponent' , 'UndefinedSymbolComponent' , 'UndefinedSymbol' )
    UndefinedSymbol.SetName( 'UndefinedSymbol' )
    UndefinedSymbol.SetAuthor( '' )
    UndefinedSymbol.SetContainer( 'localhost/FactoryServer' )
    UndefinedSymbol.SetComment( 'UndefinedSymbol from UndefinedSymbolComponent' )
    UndefinedSymbol.Coords( 146 , 166 )
    IUndefinedSymbolGate = UndefinedSymbol.GetInPort( 'Gate' )
    OUndefinedSymbolreturn = UndefinedSymbol.GetOutPort( 'return' )
    OUndefinedSymbolGate = UndefinedSymbol.GetOutPort( 'Gate' )
    
    # Output Ports of the graph
    #OUndefinedSymbolreturn = UndefinedSymbol.GetOutPort( 'return' )
    return GraphUndefinedSymbol


GraphUndefinedSymbol = DefGraphUndefinedSymbol()
