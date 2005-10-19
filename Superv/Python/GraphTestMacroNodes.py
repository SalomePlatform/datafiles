
from SuperV import *

GraphMacroNodes = Graph( '/home/Salome2/Ecole_Ete_a6/SUPERV_install/examples/GraphEssai.xml' )

GraphMacroNodes.PrintLinks()

GraphMacroNodes.SetName('GraphMacroNodes')

Macro_SyrStruct = GraphMacroNodes.MNode( '/home/Salome2/Ecole_Ete_a6/SUPERV_install/examples/SyrStruct.xml' )

Macro_SyrStruct.PrintPorts()

GraphMacroNodes.PrintPorts()

GraphMacroNodes.PrintLinks()

GraphMacroNodes.Print()

Macro_SyrStruct.Print()

exec GraphMacroNodes.ListNodes('GraphMacroNodes')

Macro_SyrStruct.Print()

Macro_SyrStruct.IsMacro()
Macro_SyrStruct.IsFlowMacro()
Macro_SyrStruct.IsStreamMacro()

SyrStruct = Macro_SyrStruct.FlowObjRef()

SyrStruct.Print()

SyrStruct.PrintPorts()

SyrStruct.PrintLinks()

SyrStruct.IsValid()
SyrStruct.IsExecutable()

exec SyrStruct.ListNodes('SyrStruct')

m3incr.Print()

m3incr.PrintPorts()

m3incr.PrintLinks()

EndOffori.Print()

EndOffori.PrintPorts()

EndOffori.PrintLinks()

EndOfwhileEven.Print()

EndOfwhileEven.PrintPorts()

EndOfwhileEven.PrintLinks()

MSyrStruct = SyrStruct.FlowObjRef()

MSyrStruct.Print()

MSyrStruct.PrintPorts()

GraphMacroNodes.IsValid()
GraphMacroNodes.IsExecutable()

GraphMacroNodes.PrintPorts()

Macro_SyrStruct_1 = GraphMacroNodes.MNode( '/home/Salome2/Ecole_Ete_a6/SUPERV_install/examples/SyrStruct.xml' )

Macro_SyrStruct_1.Print()

Macro_SyrStruct_1.IsMacro()
Macro_SyrStruct_1.IsFlowMacro()
Macro_SyrStruct_1.IsStreamMacro()

SyrStruct_1 = Macro_SyrStruct_1.FlowObjRef()

SyrStruct_1.Print()

GraphMacroNodes.IsValid()
GraphMacroNodes.IsExecutable()

GraphMacroNodes.PrintPorts()

MSyrStruct_1 = SyrStruct_1.FlowObjRef()

MSyrStruct_1.Print()

MSyrStruct_1.PrintPorts()



GraphMacroNodes.Export( '/home/Salome2/Ecole_Ete_a6/SUPERV_build/examples/GraphMacroNodes.xml' )

SyrStruct.Name()
SyrStruct_1.Name()

GraphMacroNodes.Run()

GraphMacroNodes.DoneW()

GraphMacroNodes.State()

Macro_SyrStruct.State()

Macro_SyrStruct_1.State()





from SuperV import *

GraphMacroNodes = Graph( '/home/Salome2/Ecole_Ete_a6/SUPERV_build/examples/GraphMacroNodes.xml' )

GraphMacroNodes.Name()

GraphMacroNodes.Export( '/tmp/GraphMacroNodes.xml' )

exec GraphMacroNodes.ListNodes('GraphMacroNodes')

GraphMacroNodes.PrintPorts()

GraphMacroNodes.PrintLinks()

Macro_SyrStruct.IsMacro()
Macro_SyrStruct.IsFlowMacro()
Macro_SyrStruct.IsStreamMacro()

Macro_SyrStruct.Print()

SyrStruct = Macro_SyrStruct.FlowObjRef()

SyrStruct.Print()

SyrStruct.PrintPorts()

SyrStruct.PrintLinks()

exec SyrStruct.ListNodes('SyrStruct')

Macro_SyrStruct.IsMacro()
Macro_SyrStruct.IsFlowMacro()
Macro_SyrStruct.IsStreamMacro()

Macro_SyrStruct.IsValid()

Macro_SyrStruct.IsExecutable()

Macro_SyrStruct_1.Print()

SyrStruct_1 = Macro_SyrStruct_1.FlowObjRef()

SyrStruct_1.Print()

SyrStruct_1.PrintPorts()

SyrStruct_1.PrintLinks()

exec SyrStruct_1.ListNodes('SyrStruct_1')

MSyrStruct = SyrStruct.FlowObjRef()

MSyrStruct.Print()

MSyrStruct_1 = SyrStruct_1.FlowObjRef()

MSyrStruct_1.Print()

GraphMacroNodes.Run()

GraphMacroNodes.DoneW()

GraphMacroNodes.State()

Macro_SyrStruct.State()

Macro_SyrStruct_1.State()




from SuperV import *

from GraphMacroNodes import *

GraphMacroNodes.IsExecutable()

GraphMacroNodes.Run()

exec GraphMacroNodes.ListNodes('GraphMacroNodes')

SyrStruct = Macro_SyrStruct.FlowObjRef()

SyrStruct.IsExecutable()

GraphMacroNodes.DoneW()

GraphMacroNodes.State()

Macro_SyrStruct.State()

Macro_SyrStruct_1.State()

SyrStruct = Macro_SyrStruct.FlowObjRef()

exec SyrStruct.ListNodes('SyrStruct')

EndOfforN.State()

SyrStruct.DoneW()

SyrStruct.State()

SyrStruct_1 = Macro_SyrStruct_1.FlowObjRef()

exec SyrStruct_1.ListNodes('SyrStruct')

EndOfforN.State()

SyrStruct_1.DoneW()

SyrStruct_1.State()

SyrStruct.PrintPorts()

Macro_SyrStruct.PrintPorts()

GraphMacroNodes.PrintPorts()

GraphMacroNodes.Run()

GraphMacroNodes.DoneW()

GraphMacroNodes.State()

Macro_SyrStruct.State()

Macro_SyrStruct_1.State()




SyrStruct.Export('/tmp/SubSyrStruct.xml')


SubSyrStruct = Graph('/tmp/SubSyrStruct.xml')

SubSyrStruct.IsValid()

SubSyrStruct.IsExecutable()

SubSyrStruct.Run()

SubSyrStruct.DoneW()

SubSyrStruct.State()

SubSyrStruct.PrintPorts()





from SuperV import *

from GraphMacroNodes import *

exec GraphMacroNodes.ListNodes('GraphMacroNodes')

SyrStruct = Macro_SyrStruct.FlowObjRef()

exec SyrStruct.ListNodes('SyrStruct')

Unused = SyrComponent.InPort('Unused','long')

SyrComponent.PrintPorts()

SyrComponent.Print()

SyrStruct.IsValid()

SyrStruct.PrintPorts()

Macro_SyrStruct.PrintPorts()

GraphMacroNodes.PrintPorts()

Unused.Destroy()

GraphMacroNodes.PrintPorts()

Macro_SyrStruct.PrintPorts()

SyrStruct.PrintPorts()

GraphMacroNodes.Run()

GraphMacroNodes.DoneW()

GraphMacroNodes.State()

Macro_SyrStruct.State()

Macro_SyrStruct_1.State()
