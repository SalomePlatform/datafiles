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

# Check the Merge of two graphs and python functions definitions
# Creation of GraphSwitch
#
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

