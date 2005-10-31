
from GraphSwitchs import *

GraphSwitchs.SetName('GraphEditSwitchs')
GraphEditSwitchs = GraphSwitchs

exec GraphEditSwitchs.ListNodes()
InitLoopSwitch.destroy()

aPyFile = os.getenv('DATA_DIR') + '/Superv/Python/GraphEditGraphSwitchs_1.py'
GraphEditSwitchs.Export( aPyFile )

InitLoop.SetName('InitLoopSwitch')
InitLoopSwitch = InitLoop
EndOfInitLoop.SetName('EndOfInitLoopSwitch')
EndOfInitLoopSwitch = EndOfInitLoop

exec InitLoopSwitch.ListPorts()
exec Switch.ListPorts()

GraphEditSwitchs.Link( OInitLoopSwitchIndex , ISwitcha )

exec EndOfInitLoopSwitch.ListPorts()
IEndOfInitLoopSwitchIndex.Link().destroy()

aPyFile = os.getenv('DATA_DIR') + '/Superv/Python/GraphEditGraphSwitchs_2.py'
GraphEditSwitchs.Export( aPyFile )

exec EndOfSwitch.ListPorts()
GraphEditSwitchs.Link(OEndOfSwitcha,IEndOfInitLoopSwitchIndex)

exec EndSwitch.ListPorts()
GraphEditSwitchs.Link(OEndSwitchGate,IEndOfInitLoopSwitchGate)

aPyFile = os.getenv('DATA_DIR') + '/Superv/Python/GraphEditGraphSwitchs_3.py'
GraphEditSwitchs.Export( aPyFile )

IsOdd_1.SetName('IsEven')
IsEven = IsOdd_1

exec IsEven.ListPorts()
IIsEvena.Link().destroy()

IIsEvenGate.Link().destroy()

exec Switch_1.ListPorts()
GraphEditSwitchs.Link(OSwitch_1Even,IIsEvenGate)

aPyFile = os.getenv('DATA_DIR') + '/Superv/Python/GraphEditGraphSwitchs_4.py'
GraphEditSwitchs.Export( aPyFile )

GraphEditSwitchs.PrintLinks()

L = GraphEditSwitchs.Link(OSwitch_1Even,IEndSwitchDefault)
L.destroy()

aPyFile = os.getenv('DATA_DIR') + '/Superv/Python/GraphEditGraphSwitchs_5.py'
GraphEditSwitchs.Export( aPyFile )

GraphEditSwitchs.Link(OSwitch_1Default,IEndSwitchDefault)

GraphEditSwitchs.Link(OSwitch_1a,IIsEvena)

GraphEditSwitchs.Export( aPyFile)

Switch_1.SetName('')

from SuperV import *

aPyFile = os.getenv('DATA_DIR') + '/Superv/Python/GraphEditGraphSwitchs_3.py'
GraphEditSwitchs = Graph( aPyFile )

