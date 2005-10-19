
from GraphSwitchs import *

GraphSwitchs.SetName('GraphEditSwitchs')
GraphEditSwitchs = GraphSwitchs

exec GraphEditSwitchs.ListNodes()
InitLoopSwitch.destroy()

GraphEditSwitchs.Export('/sal_01/salome/SalomePALHead_15_11_2004/SUPERV_SRC/examples/GraphEditGraphSwitchs_1.py')

InitLoop.SetName('InitLoopSwitch')
InitLoopSwitch = InitLoop
EndOfInitLoop.SetName('EndOfInitLoopSwitch')
EndOfInitLoopSwitch = EndOfInitLoop

exec InitLoopSwitch.ListPorts()
exec Switch.ListPorts()

GraphEditSwitchs.Link( OInitLoopSwitchIndex , ISwitcha )

exec EndOfInitLoopSwitch.ListPorts()
IEndOfInitLoopSwitchIndex.Link().destroy()

GraphEditSwitchs.Export('/sal_01/salome/SalomePALHead_15_11_2004/SUPERV_SRC/examples/GraphEditGraphSwitchs_2.py')

exec EndOfSwitch.ListPorts()
GraphEditSwitchs.Link(OEndOfSwitcha,IEndOfInitLoopSwitchIndex)

exec EndSwitch.ListPorts()
GraphEditSwitchs.Link(OEndSwitchGate,IEndOfInitLoopSwitchGate)

GraphEditSwitchs.Export('/sal_01/salome/SalomePALHead_15_11_2004/SUPERV_SRC/examples/GraphEditGraphSwitchs_3.py')

IsOdd_1.SetName('IsEven')
IsEven = IsOdd_1

exec IsEven.ListPorts()
IIsEvena.Link().destroy()

IIsEvenGate.Link().destroy()

exec Switch_1.ListPorts()
GraphEditSwitchs.Link(OSwitch_1Even,IIsEvenGate)

GraphEditSwitchs.Export('/sal_01/salome/SalomePALHead_15_11_2004/SUPERV_SRC/examples/GraphEditGraphSwitchs_4.py')

GraphEditSwitchs.PrintLinks()

L = GraphEditSwitchs.Link(OSwitch_1Even,IEndSwitchDefault)
L.destroy()

GraphEditSwitchs.Export('/sal_01/salome/SalomePALHead_15_11_2004/SUPERV_SRC/examples/GraphEditGraphSwitchs_5.py')

GraphEditSwitchs.Link(OSwitch_1Default,IEndSwitchDefault)

GraphEditSwitchs.Link(OSwitch_1a,IIsEvena)

GraphEditSwitchs.Export('/sal_01/salome/SalomePALHead_15_11_2004/SUPERV_SRC/examples/GraphEditGraphSwitchs_5.py')

Switch_1.SetName('')

from SuperV import *

GraphEditSwitchs = Graph('/sal_01/salome/SalomePALHead_15_11_2004/SUPERV_SRC/examples/GraphEditGraphSwitchs_3.xml')

