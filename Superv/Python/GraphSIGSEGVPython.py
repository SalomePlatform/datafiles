
# Generated python file of Graph GraphSIGSEGVPython

from SuperV import *

# Graph creation of GraphSIGSEGVPython
def DefGraphSIGSEGVPython() :
    GraphSIGSEGVPython = Graph( 'GraphSIGSEGVPython' )
    GraphSIGSEGVPython.SetName( 'GraphSIGSEGVPython' )
    GraphSIGSEGVPython.SetAuthor( 'JR' )
    GraphSIGSEGVPython.SetComment( '' )
    GraphSIGSEGVPython.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    # Creation of InLine Nodes
    PySIGSEGVPython = []
    PySIGSEGVPython.append( 'def SIGSEGVPython() :   ' )
    PySIGSEGVPython.append( '	import libSIGNALSComponent_Swig  ' )
    PySIGSEGVPython.append( '	s = libSIGNALSComponent_Swig.SIGNALSComponentEngine()    ' )
    PySIGSEGVPython.append( '	s.SIGSEGVfunc()    ' )
    PySIGSEGVPython.append( ' ' )
    SIGSEGVPython = GraphSIGSEGVPython.INode( 'SIGSEGVPython' , PySIGSEGVPython )
    SIGSEGVPython.SetName( 'SIGSEGVPython' )
    SIGSEGVPython.SetAuthor( '' )
    SIGSEGVPython.SetComment( 'Compute Node' )
    SIGSEGVPython.Coords( 105 , 143 )
    ISIGSEGVPythonGate = SIGSEGVPython.GetInPort( 'Gate' )
    OSIGSEGVPythonGate = SIGSEGVPython.GetOutPort( 'Gate' )
    
    # Output Ports of the graph
    return GraphSIGSEGVPython


GraphSIGSEGVPython = DefGraphSIGSEGVPython()
