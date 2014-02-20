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

# Generated python file of Graph GraphLoopDoWhile
#
from SuperV import *

# Graph creation of GraphLoopDoWhile
def DefGraphLoopDoWhile() :
    GraphLoopDoWhile = Graph( 'GraphLoopDoWhile' )
    GraphLoopDoWhile.SetName( 'GraphLoopDoWhile' )
    GraphLoopDoWhile.SetAuthor( 'JR' )
    GraphLoopDoWhile.SetComment( '' )
    GraphLoopDoWhile.Coords( 0 , 0 )
    
    # Creation of Factory Nodes
    
    # Creation of Loop Nodes
    PyLoop = []
    PyMoreLoop = []
    PyMoreLoop.append( '' )
    PyNextLoop = []
    PyNextLoop.append( 'def LoopWhileNext(Index,Max) :   ' )
    PyNextLoop.append( '	Index = Index + 1   ' )
    PyNextLoop.append( '	return Index,Max   ' )
    PyNextLoop.append( '' )
    Loop,EndLoop = GraphLoopDoWhile.LNode( '' , PyLoop , '' , PyMoreLoop , 'LoopWhileNext' , PyNextLoop )
    EndLoop.SetName( 'EndLoop' )
    EndLoop.SetAuthor( '' )
    EndLoop.SetComment( 'Compute Node' )
    EndLoop.Coords( 414 , 232 )
    PyEndLoop = []
    PyEndLoop.append( 'import time    ' )
    PyEndLoop.append( 'def DoWhile(DoLoop,Index,Max) :   ' )
    PyEndLoop.append( '	print 'DoWhile',DoLoop,Index,Max ' )
    PyEndLoop.append( '	time.sleep(2)     ' )
    PyEndLoop.append( '	if Index == Max :     ' )
    PyEndLoop.append( '		DoLoop = 0     ' )
    PyEndLoop.append( '	else :     ' )
    PyEndLoop.append( '		DoLoop = 1     ' )
    PyEndLoop.append( '	print 'DoWhile',DoLoop,Index,Max ' )
    PyEndLoop.append( '	return DoLoop,Index,Max     ' )
    EndLoop.SetPyFunction( 'DoWhile' , PyEndLoop )
    ILoopDoLoop = Loop.GetInPort( 'DoLoop' )
    ILoopIndex = Loop.InPort( 'Index' , 'long' )
    ILoopMax = Loop.InPort( 'Max' , 'long' )
    ILoopGate = Loop.GetInPort( 'Gate' )
    OLoopDoLoop = Loop.GetOutPort( 'DoLoop' )
    OLoopIndex = Loop.GetOutPort( 'Index' )
    OLoopMax = Loop.GetOutPort( 'Max' )
    IEndLoopDoLoop = EndLoop.GetInPort( 'DoLoop' )
    IEndLoopIndex = EndLoop.GetInPort( 'Index' )
    IEndLoopMax = EndLoop.GetInPort( 'Max' )
    IEndLoopGate = EndLoop.GetInPort( 'Gate' )
    OEndLoopDoLoop = EndLoop.GetOutPort( 'DoLoop' )
    OEndLoopIndex = EndLoop.GetOutPort( 'Index' )
    OEndLoopMax = EndLoop.GetOutPort( 'Max' )
    Loop.SetName( 'Loop' )
    Loop.SetAuthor( '' )
    Loop.SetComment( 'Compute Node' )
    Loop.Coords( 105 , 226 )
    
    # Creation of Links
    LLoopIndexEndLoopIndex = GraphLoopDoWhile.Link( OLoopIndex , IEndLoopIndex )
    
    LLoopMaxEndLoopMax = GraphLoopDoWhile.Link( OLoopMax , IEndLoopMax )
    
    # Input datas
    ILoopIndex.Input( 5 )
    ILoopMax.Input( 10 )
    
    # Output Ports of the graph
    #OEndLoopIndex = EndLoop.GetOutPort( 'Index' )
    #OEndLoopMax = EndLoop.GetOutPort( 'Max' )
    return GraphLoopDoWhile


GraphLoopDoWhile = DefGraphLoopDoWhile()
