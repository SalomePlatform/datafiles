
# Generated python file of Graph GraphInLines

from SuperV import *
# Graph creation 
GraphInLines = Graph( 'GraphInLines' )
GraphInLines.SetName( 'GraphInLines' )
GraphInLines.SetAuthor( '' )
GraphInLines.SetComment( '' )
GraphInLines.Coords( 0 , 0 )

# Creation of Factory Nodes

# Creation of InLine Nodes
PyAdd = []
PyAdd.append( 'def Add(a,b) :  ' )
PyAdd.append( '    return a+b  ' )
PyAdd.append( '' )
Add = GraphInLines.INode( 'Add' , PyAdd )
Add.InPort( 'a' , 'long' )
Add.InPort( 'b' , 'long' )
Add.OutPort( 'f' , 'long' )
Add.SetName( 'Add' )
Add.SetAuthor( '' )
Add.SetComment( 'Python function' )
Add.Coords( 351 , 77 )

PySub = []
PySub.append( 'def Sub(a,b) : ' )
PySub.append( '    return a-b ' )
PySub.append( '' )
Sub = GraphInLines.INode( 'Sub' , PySub )
Sub.InPort( 'a' , 'long' )
Sub.InPort( 'b' , 'long' )
Sub.OutPort( 'f' , 'long' )
Sub.SetName( 'Sub' )
Sub.SetAuthor( '' )
Sub.SetComment( 'Python function' )
Sub.Coords( 86 , 333 )

PyMul = []
PyMul.append( 'def Mul(a,b) : ' )
PyMul.append( '    return a*b ' )
Mul = GraphInLines.INode( 'Mul' , PyMul )
Mul.InPort( 'a' , 'long' )
Mul.InPort( 'b' , 'long' )
Mul.OutPort( 'Result' , 'long' )
Mul.SetName( 'Mul' )
Mul.SetAuthor( '' )
Mul.SetComment( 'Python function' )
Mul.Coords( 616 , 247 )

# Creation of Links
Addf = Add.Port( 'f' )
Mula = GraphInLines.Link( Addf , Mul.Port( 'a' ) )
Mula.AddCoord( 1 , 569 , 326 )
Mula.AddCoord( 2 , 569 , 158 )

Subf = Sub.Port( 'f' )
Mulb = GraphInLines.Link( Subf , Mul.Port( 'b' ) )
Mulb.AddCoord( 1 , 283 , 358 )
Mulb.AddCoord( 2 , 281 , 413 )

Addb = GraphInLines.Link( Subf , Add.Port( 'b' ) )
Addb.AddCoord( 1 , 283 , 187 )
Addb.AddCoord( 2 , 282 , 356 )
Addb.AddCoord( 3 , 281 , 414 )

# Creation of Input datas
Adda = Add.Input( 'a' , 1)
Suba = Sub.Input( 'a' , 3)
Subb = Sub.Input( 'b' , 4)

# Creation of Output variables
MulResult = Mul.Port( 'Result' )

GraphInLines.Run()

GraphInLines.DoneW()

GraphInLines.PrintPorts()

