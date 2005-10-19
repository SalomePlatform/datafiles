from GraphEssai import *
import time

exec GraphEssai.ListNodes('GraphEssai')

GraphEssai.Run()
time.sleep(10)
GraphEssai.Kill()
print 'Add :',Add.State()
print 'Sub :',Sub.State()
print 'Mul :',Mul.State()
print 'Div :',Div.State()
print 'GraphEssai :',GraphEssai.State()


GraphEssai.Run()
time.sleep(5)
GraphEssai.Suspend()
print 'Add :',Add.State()
print 'Sub :',Sub.State()
print 'Mul :',Mul.State()
print 'Div :',Div.State()
print 'GraphEssai :',GraphEssai.State()
GraphEssai.Resume()
time.sleep(5)
print 'Add :',Add.State()
print 'Sub :',Sub.State()
print 'Mul :',Mul.State()
print 'Div :',Div.State()
print 'GraphEssai :',GraphEssai.State()

GraphEssai.DoneW()
GraphEssai.PrintPorts()
time.sleep(1)
print 'Add :',Add.State()
print 'Sub :',Sub.State()
print 'Mul :',Mul.State()
print 'Div :',Div.State()
print 'GraphEssai :',GraphEssai.State()

