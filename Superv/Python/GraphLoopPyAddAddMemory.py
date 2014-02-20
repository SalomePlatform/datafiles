# Copyright (C) 2007-2014  CEA/DEN, EDF R&D, OPEN CASCADE
#
# Copyright (C) 2003-2007  OPEN CASCADE, EADS/CCR, LIP6, CEA/DEN,
# CEDRAT, EDF R&D, LEG, PRINCIPIA R&D, BUREAU VERITAS
#
# This library is free software; you can redistribute it and/or
# modify it under the terms of the GNU Lesser General Public
# License as published by the Free Software Foundation; either
# version 2.1 of the License, or (at your option) any later version.
#
# This library is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
# Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public
# License along with this library; if not, write to the Free Software
# Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307 USA
#
# See http://www.salome-platform.org/ or email : webmaster.salome@opencascade.com
#

# Generated python file of Graph GraphLoopPyAddAddMemory
#
from SuperV import *

# Graph creation of GraphLoopPyAddAddMemory
def DefGraphLoopPyAddAddMemory() :
    GraphLoopPyAddAddMemory = Graph( 'GraphLoopPyAddAddMemory' )
    GraphLoopPyAddAddMemory.SetName( 'GraphLoopPyAddAddMemory' )
    GraphLoopPyAddAddMemory.SetAuthor( 'JR' )
    GraphLoopPyAddAddMemory.SetComment( 'For solving of memory leaks' )
    GraphLoopPyAddAddMemory.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    AddWithoutSleep = GraphLoopPyAddAddMemory.FNode( 'AddComponent' , 'AddComponent' , 'AddWithoutSleep' )
    AddWithoutSleep.SetName( 'AddWithoutSleep' )
    AddWithoutSleep.SetAuthor( '' )
    AddWithoutSleep.SetContainer( 'localhost/FactoryServer' )
    AddWithoutSleep.SetComment( 'AddWithoutSleep from AddComponent' )
    AddWithoutSleep.Coords( 255 , 352 )
    IAddWithoutSleepx = AddWithoutSleep.GetInPort( 'x' )
    IAddWithoutSleepy = AddWithoutSleep.GetInPort( 'y' )
    IAddWithoutSleepGate = AddWithoutSleep.GetInPort( 'Gate' )
    OAddWithoutSleepFuncValue = AddWithoutSleep.GetOutPort( 'FuncValue' )
    OAddWithoutSleepz = AddWithoutSleep.GetOutPort( 'z' )
    OAddWithoutSleepGate = AddWithoutSleep.GetOutPort( 'Gate' )
    
    # Creation of InLine Nodes
    PyPyAdd = []
    PyPyAdd.append( 'def PyAdd(a,b) :  ' )
    PyPyAdd.append( '    return a,a+b  ' )
    PyAdd = GraphLoopPyAddAddMemory.INode( 'PyAdd' , PyPyAdd )
    PyAdd.SetName( 'PyAdd' )
    PyAdd.SetAuthor( '' )
    PyAdd.SetComment( 'Compute Node' )
    PyAdd.Coords( 266 , 188 )
    IPyAdda = PyAdd.InPort( 'a' , 'long' )
    IPyAddb = PyAdd.InPort( 'b' , 'long' )
    IPyAddGate = PyAdd.GetInPort( 'Gate' )
    OPyAdda = PyAdd.OutPort( 'a' , 'long' )
    OPyAddc = PyAdd.OutPort( 'c' , 'long' )
    OPyAddGate = PyAdd.GetOutPort( 'Gate' )
    
    # Creation of Loop Nodes
    PyInit = []
    PyInit.append( 'def Init(Index,Min,Max,Incr) :    ' )
    PyInit.append( '    if Min <= Max :    ' )
    PyInit.append( '        Index = Min    ' )
    PyInit.append( '    else :    ' )
    PyInit.append( '        Index = Max    ' )
    PyInit.append( '    return Index,Min,Max,Incr    ' )
    PyMoreInit = []
    PyMoreInit.append( 'def More(Index,Min,Max,Incr) :    ' )
    PyMoreInit.append( '    if Index < Max :    ' )
    PyMoreInit.append( '        DoLoop = 1    ' )
    PyMoreInit.append( '    else :    ' )
    PyMoreInit.append( '        DoLoop = 0    ' )
    PyMoreInit.append( '    return DoLoop,Index,Min,Max,Incr    ' )
    PyNextInit = []
    PyNextInit.append( 'def Next(Index,Min,Max,Incr) :    ' )
    PyNextInit.append( '    Index = Index + Incr    ' )
    PyNextInit.append( '    return Index,Min,Max,Incr   ' )
    Init,EndInit = GraphLoopPyAddAddMemory.LNode( 'Init' , PyInit , 'More' , PyMoreInit , 'Next' , PyNextInit )
    EndInit.SetName( 'EndInit' )
    EndInit.SetAuthor( '' )
    EndInit.SetComment( 'Compute Node' )
    EndInit.Coords( 495 , 262 )
    PyEndInit = []
    EndInit.SetPyFunction( '' , PyEndInit )
    IInitDoLoop = Init.GetInPort( 'DoLoop' )
    IInitIndex = Init.InPort( 'Index' , 'long' )
    IInitMin = Init.InPort( 'Min' , 'long' )
    IInitMax = Init.InPort( 'Max' , 'long' )
    IInitIncr = Init.InPort( 'Incr' , 'long' )
    IInitGate = Init.GetInPort( 'Gate' )
    OInitDoLoop = Init.GetOutPort( 'DoLoop' )
    OInitIndex = Init.GetOutPort( 'Index' )
    OInitMin = Init.GetOutPort( 'Min' )
    OInitMax = Init.GetOutPort( 'Max' )
    OInitIncr = Init.GetOutPort( 'Incr' )
    IEndInitDoLoop = EndInit.GetInPort( 'DoLoop' )
    IEndInitIndex = EndInit.GetInPort( 'Index' )
    IEndInitMin = EndInit.GetInPort( 'Min' )
    IEndInitMax = EndInit.GetInPort( 'Max' )
    IEndInitIncr = EndInit.GetInPort( 'Incr' )
    IEndInitGate = EndInit.GetInPort( 'Gate' )
    OEndInitDoLoop = EndInit.GetOutPort( 'DoLoop' )
    OEndInitIndex = EndInit.GetOutPort( 'Index' )
    OEndInitMin = EndInit.GetOutPort( 'Min' )
    OEndInitMax = EndInit.GetOutPort( 'Max' )
    OEndInitIncr = EndInit.GetOutPort( 'Incr' )
    OEndInitGate = EndInit.GetOutPort( 'Gate' )
    Init.SetName( 'Init' )
    Init.SetAuthor( '' )
    Init.SetComment( 'Compute Node' )
    Init.Coords( 17 , 257 )
    
    # Creation of Links
    LInitIndexAddWithoutSleepx = GraphLoopPyAddAddMemory.Link( OInitIndex , IAddWithoutSleepx )
    
    LInitIndexPyAdda = GraphLoopPyAddAddMemory.Link( OInitIndex , IPyAdda )
    
    LInitMinEndInitMin = GraphLoopPyAddAddMemory.Link( OInitMin , IEndInitMin )
    
    LInitMaxEndInitMax = GraphLoopPyAddAddMemory.Link( OInitMax , IEndInitMax )
    
    LInitMaxAddWithoutSleepy = GraphLoopPyAddAddMemory.Link( OInitMax , IAddWithoutSleepy )
    
    LInitMaxPyAddb = GraphLoopPyAddAddMemory.Link( OInitMax , IPyAddb )
    
    LInitIncrEndInitIncr = GraphLoopPyAddAddMemory.Link( OInitIncr , IEndInitIncr )
    
    LAddWithoutSleepGateEndInitGate = GraphLoopPyAddAddMemory.Link( OAddWithoutSleepGate , IEndInitGate )
    
    LPyAddaEndInitIndex = GraphLoopPyAddAddMemory.Link( OPyAdda , IEndInitIndex )
    
    # Input datas
    IInitIndex.Input( 0 )
    IInitMin.Input( 5 )
    IInitMax.Input( 100000 )
    IInitIncr.Input( 1 )
    
    # Output Ports of the graph
    #OEndInitIndex = EndInit.GetOutPort( 'Index' )
    #OEndInitMin = EndInit.GetOutPort( 'Min' )
    #OEndInitMax = EndInit.GetOutPort( 'Max' )
    #OEndInitIncr = EndInit.GetOutPort( 'Incr' )
    #OAddWithoutSleepFuncValue = AddWithoutSleep.GetOutPort( 'FuncValue' )
    #OAddWithoutSleepz = AddWithoutSleep.GetOutPort( 'z' )
    #OPyAddc = PyAdd.GetOutPort( 'c' )
    return GraphLoopPyAddAddMemory


GraphLoopPyAddAddMemory = DefGraphLoopPyAddAddMemory()
