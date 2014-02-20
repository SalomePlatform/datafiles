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
#  File   : GraphFactorial.py
#  Module : SuperVisionTest
#
from SuperV import *

GraphFactorial = Graph('GraphFactorial')

eval = GraphFactorial.Node('FactorialComponent','FactorialComponent','eval')
eval.SetContainer('Server3Py')

GraphFactorial.IsValid()

GraphFactorial.Run( 3 )
GraphFactorial.DoneW()
GraphFactorial.State()
eval.GetComponentName()
eval.GetContainer()
GraphFactorial.PrintPorts()
eval.CpuUsed()

eval.SetContainer('Server4Py')
GraphFactorial.Run( 4 )
GraphFactorial.DoneW()
GraphFactorial.State()
eval.GetComponentName()
eval.GetContainer()
GraphFactorial.PrintPorts()
eval.CpuUsed()

eval.SetContainer('Server5Py')
GraphFactorial.Run( 5 )
GraphFactorial.DoneW()
GraphFactorial.State()
eval.GetComponentName()
eval.GetContainer()
GraphFactorial.PrintPorts()
eval.CpuUsed()
