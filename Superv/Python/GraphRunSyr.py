#  Copyright (C) 2003  CEA/DEN, EDF R&D
#
#
#
#  File   : GraphRunSyr.py
#  Module : SuperVisionTest

from SuperV import *

# Warning this script has an IOR (object reference) as Input :
# You may have to redefine it with the result of :
#         SyrStruct.ComponentRef( 'FactoryServer' , 'SyrComponent' )
# See the Input Port forN.InPort( 'SyrComponent' , 'ComponentRef' )

#SyrStruct = Graph('../share/salome/resources/SyrStruct.xml')
SyrStruct = Graph('/home/data/jr_HEAD/build/share/salome/resources/SyrStruct.xml')

exec SyrStruct.ListNodes()

forN.Input('min',5)
forN.Input('max',8)

SyrStruct.Start()

endforN.State()

SyrStruct.State()

endforN.Suspend()

forN.State()

N = forN.Port( 'N' )
EndN = endwhileNotOne.Port( 'N' )
K = endforN.Port( 'K' )

forN.Resume()

while SyrStruct.IsDone() == 0 :
    endforN.SuspendedW()
    if SyrStruct.IsDone() == 0 :
        print N.ToString(),'-->',EndN.ToString(),'with',K.ToString(),'steps'
        endforN.Resume()

SyrStruct.State()

SyrStruct.PrintPorts()
