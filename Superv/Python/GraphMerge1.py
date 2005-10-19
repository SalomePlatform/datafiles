
# Check the Merge of two graphs and python functions definitions

# Creation of GraphSwitch
from GraphSwitch import *

# Creation of GraphSwitch1
from GraphSwitch1 import *

# Merge of GraphSwitch1 in GraphSwitch
statmerge = GraphSwitch.Merge( GraphSwitch1 )
if statmerge == 0 :
    print "Failed to merge GraphSwitch1 in GraphSwitch"

# Create a variable for each node of GraphSwitch :
# IsOdd,IsOdd_1,InitLoopSwitch,InitLoop,EndOfInitLoopSwitch,EndOfInitLoop,Switch,Switch_1,EndOfSwitch,EndSwitch
exec GraphSwitch.ListNodes()

funcname = InitLoopSwitch.PyInitName()
funcname1 = InitLoop.PyInitName()
print "Init python function names of InitLoopSwitch and InitLoop :",funcname,funcname1
InitLoop.PyInit()
# Erase python functions of InitLoop
InitLoop.SetPyInit( funcname , [] )
InitLoop.PyInit()
InitLoop.SetPyMore( InitLoop.PyMoreName() , [] )
InitLoop.PyMore()
InitLoop.SetPyNext( InitLoop.PyNextName() , [] )
InitLoop.PyNext()

IsOdd.SetPyFunction( IsOdd.PyFuncName() , [] )
IsOdd.PyFunction()

# Print Input and Output Ports values of InitLoopSwitch
InitLoopSwitch.PrintPorts()

# Print Input and Output Ports values of InitLoop
InitLoop.PrintPorts()

# Print Input and Output Ports values of GraphSwitch
GraphSwitch.PrintPorts()

# Start asynchronous execution of GraphSwitch
GraphSwitch.Run()

# Wait for completion of GraphSwitch
GraphSwitch.DoneW()

# Print the state of GraphSwitch
GraphSwitch.State()

# Print the results of GraphSwitch
GraphSwitch.PrintPorts()

GraphSwitch.Export( "../GraphPyFunctions.xml" )

