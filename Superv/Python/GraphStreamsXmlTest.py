from SuperV import *

FlowGraph = Graph( 'FlowGraph' )
Add = FlowGraph.FNode( 'AddComponent' , 'AddComponent' , 'Add' )

Sub = FlowGraph.FNode( 'SubComponent' , 'SubComponent' , 'Sub' )
Addz = Add.GetOutStreamPort( 'z' )
if Addz != None :
    print "Error : GetOutStreamPort of a FlowPort in a FlowGraph"
else :
    print 'None : Ok'

Addz = Add.Port( 'z' )
try :
    Suby = FlowGraph.StreamLink( Addz , Sub.Port( 'y' ) )
    print "Error : creation of a StreamLink in a FlowGraph"
except :
    print "Ok"

links = FlowGraph.StreamLinks()
if len(links) != 0 :
    print "Error : StreamLinks in a FlowGraph"

ports = FlowGraph.StreamPorts()
if len( ports ) != 0 :
    print "Error : StreamPorts in a FlowGraph"

links = Add.StreamLinks()
if len(links) != 0 :
    print "Error : StreamLinks in a FlowNode"

ports = Add.StreamPorts()
if len( ports ) != 0 :
    print "Error : StreamPorts in a FlowNode"

try :
    FlowGraph.SetStreamParams( 100 , SUPERV.WithoutTrace , 10. )
except :
    print "No SetStreamParams Ok"

try :
    Timeout,DataStreamTrace,DeltaTime = FlowGraph.StreamParams()
except :
    print "No StreamParams Ok"




from SuperV import *

anXmlFile = os.getenv('DATA_DIR') + '/Superv/Graphs/GraphStreams.xml'
GraphStreams = StreamGraph( anXmlFile )

GraphStreams.PrintPorts()
GraphStreams.PrintLinks()

exec GraphStreams.ListNodes()
Add.PrintPorts()
Add.PrintLinks()

exec Loop.ListPorts()
ILoopIndex.Print()
OLoopIndex.Print()
exec EndLoop.ListPorts()
IEndLoopGate.Print()
OEndLoopx_Sub.Print()
exec Add.ListPorts()
IAddx.Print()
IAddistream.Print()
OAddOStream.Print()
exec Sub.ListPorts()
exec Mul.ListPorts()
exec Div.ListPorts()
exec Add_1.ListPorts()
exec Sub_1.ListPorts()
exec Mul_1.ListPorts()
exec Div_1.ListPorts()
exec  Add.ListLinks()
LLoopIndexAddx.Print()
LAddzMuly.Print()
LDiv_1ostreamAddistream.Print()
LAddOStreamSubIstream.Print()


GraphStreams.IsExecutable()

GraphStreams.Run()
GraphStreams.DoneW()
GraphStreams.PrintPorts()



subgraphs = GraphStreams.SubGraphsNumber()
i = 1
while i <= subgraphs :
    nodes = GraphStreams.SubGraphsNodes( i )
    j = 0
    while j < len(nodes) :
        print 'SubGraph',i,nodes[j].Name()
        j = j + 1
    i = i + 1


substreamgraphs = GraphStreams.SubStreamGraphsNumber()
i = 1
while i <= substreamgraphs :
    nodes = GraphStreams.SubStreamGraphsNodes( i )
    j = 0
    while j < len(nodes) :
        print 'SubStreamGraph',i,nodes[j].Name()
        j = j + 1
    i = i + 1

