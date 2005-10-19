#  Copyright (C) 2003  CEA/DEN, EDF R&D
#
#
#
#  File   : myFactorialPy.py
#  Module : SuperVisionTest

from SuperV import *

myPy = Graph('myPy')

eval = myPy.Node('FactorialComponent','FactorialComponent','eval')
eval.SetContainer('FactoryServerPy')

myPy.IsValid()

myPy.PrintPorts()

myPy.Run( 3 )

myPy.DoneW()

print myPy.State()

myPy.PrintPorts()
