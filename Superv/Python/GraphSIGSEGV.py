
# Generated python file of Graph GraphSIGSEGV

from SuperV import *

# Graph creation of GraphSIGSEGV
def DefGraphSIGSEGV() :
    GraphSIGSEGV = Graph( 'GraphSIGSEGV' )
    GraphSIGSEGV.SetName( 'GraphSIGSEGV' )
    GraphSIGSEGV.SetAuthor( 'JR' )
    GraphSIGSEGV.SetComment( '' )
    GraphSIGSEGV.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    SIGSEGVfunc = GraphSIGSEGV.FNode( 'SIGNALSComponent' , 'SIGNALSComponent' , 'SIGSEGVfunc' )
    SIGSEGVfunc.SetName( 'SIGSEGVfunc' )
    SIGSEGVfunc.SetAuthor( '' )
    SIGSEGVfunc.SetContainer( 'localhost/FactoryServer' )
    SIGSEGVfunc.SetComment( 'SIGSEGVfunc from SIGNALSComponent' )
    SIGSEGVfunc.Coords( 152 , 197 )
    ISIGSEGVfuncGate = SIGSEGVfunc.GetInPort( 'Gate' )
    OSIGSEGVfuncreturn = SIGSEGVfunc.GetOutPort( 'return' )
    OSIGSEGVfuncGate = SIGSEGVfunc.GetOutPort( 'Gate' )
    
    # Output Ports of the graph
    #OSIGSEGVfuncreturn = SIGSEGVfunc.GetOutPort( 'return' )
    return GraphSIGSEGV


GraphSIGSEGV = DefGraphSIGSEGV()
