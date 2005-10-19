
# Generated python file of Graph GraphSIGFPE

from SuperV import *

# Graph creation of GraphSIGFPE
def DefGraphSIGFPE() :
    GraphSIGFPE = Graph( 'GraphSIGFPE' )
    GraphSIGFPE.SetName( 'GraphSIGFPE' )
    GraphSIGFPE.SetAuthor( 'JR' )
    GraphSIGFPE.SetComment( '' )
    GraphSIGFPE.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    SIGFPEfunc = GraphSIGFPE.FNode( 'SIGNALSComponent' , 'SIGNALSComponent' , 'SIGFPEfunc' )
    SIGFPEfunc.SetName( 'SIGFPEfunc' )
    SIGFPEfunc.SetAuthor( '' )
    SIGFPEfunc.SetContainer( 'localhost/FactoryServer' )
    SIGFPEfunc.SetComment( 'SIGFPEfunc from SIGNALSComponent' )
    SIGFPEfunc.Coords( 134 , 137 )
    ISIGFPEfunca = SIGFPEfunc.GetInPort( 'a' )
    ISIGFPEfuncb = SIGFPEfunc.GetInPort( 'b' )
    ISIGFPEfuncGate = SIGFPEfunc.GetInPort( 'Gate' )
    OSIGFPEfuncreturn = SIGFPEfunc.GetOutPort( 'return' )
    OSIGFPEfuncGate = SIGFPEfunc.GetOutPort( 'Gate' )
    
    # Input datas
    ISIGFPEfunca.Input( 1 )
    ISIGFPEfuncb.Input( 0 )
    
    # Output Ports of the graph
    #OSIGFPEfuncreturn = SIGFPEfunc.GetOutPort( 'return' )
    return GraphSIGFPE


GraphSIGFPE = DefGraphSIGFPE()
