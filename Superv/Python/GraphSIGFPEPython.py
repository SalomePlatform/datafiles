
# Generated python file of Graph SIGFPEPython

from SuperV import *

# Graph creation of SIGFPEPython
def DefSIGFPEPython() :
    SIGFPEPython = Graph( 'SIGFPEPython' )
    SIGFPEPython.SetName( 'SIGFPEPython' )
    SIGFPEPython.SetAuthor( 'JR' )
    SIGFPEPython.SetComment( '' )
    SIGFPEPython.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    # Creation of InLine Nodes
    PySIGFPEPython = []
    PySIGFPEPython.append( 'def SIGFPEPython() :   ' )
    PySIGFPEPython.append( '	import libSIGNALSComponent_Swig  ' )
    PySIGFPEPython.append( '	s = libSIGNALSComponent_Swig.SIGNALSComponentEngine()     ' )
    PySIGFPEPython.append( '	s.SIGFPEfunc(1,0)     ' )
    PySIGFPEPython.append( '  ' )
    SIGFPEPython = SIGFPEPython.INode( 'SIGFPEPython' , PySIGFPEPython )
    SIGFPEPython.SetName( 'SIGFPEPython' )
    SIGFPEPython.SetAuthor( '' )
    SIGFPEPython.SetComment( 'Compute Node' )
    SIGFPEPython.Coords( 118 , 159 )
    ISIGFPEPythonGate = SIGFPEPython.GetInPort( 'Gate' )
    OSIGFPEPythonGate = SIGFPEPython.GetOutPort( 'Gate' )
    
    # Output Ports of the graph
    return SIGFPEPython


SIGFPEPython = DefSIGFPEPython()
