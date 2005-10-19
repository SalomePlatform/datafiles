
# Generated python file of Graph GraphConvertLongCheck

from SuperV import *
# Graph creation 
GraphConvertLongCheck = Graph( 'GraphConvertLongCheck' )
GraphConvertLongCheck.SetName( 'GraphConvertLongCheck' )
GraphConvertLongCheck.SetAuthor( 'JR' )
GraphConvertLongCheck.SetComment( 'Check conversions of Long' )
GraphConvertLongCheck.Coords( 0 , 0 )

# Creation of Factory Nodes

MiscTypes = GraphConvertLongCheck.FNode( 'TypesCheck' , 'TypesCheck' , 'MiscTypes' )
MiscTypes.SetName( 'MiscTypes' )
MiscTypes.SetAuthor( '' )
MiscTypes.SetContainer( 'localhost/FactoryServer' )
MiscTypes.SetComment( 'MiscTypes from TypesCheck' )
MiscTypes.Coords( 284 , 28 )

# Creation of InLine Nodes
PyLong = []
PyLong.append( 'def Long() :    ' )
PyLong.append( '    aLong = 2147483647 ' )
PyLong.append( '    print type( aLong ),"aLong",aLong  ' )
PyLong.append( '    return aLong    ' )
PyLong.append( ' ' )
Long = GraphConvertLongCheck.INode( 'Long' , PyLong )
Long.OutPort( 'OutLong' , 'long' )
Long.SetName( 'Long' )
Long.SetAuthor( 'JR' )
Long.SetComment( 'InLine Node' )
Long.Coords( 14 , 114 )

# Creation of Links
LongOutLong = Long.Port( 'OutLong' )
MiscTypesInString = GraphConvertLongCheck.Link( LongOutLong , MiscTypes.Port( 'InString' ) )

MiscTypesInBool = GraphConvertLongCheck.Link( LongOutLong , MiscTypes.Port( 'InBool' ) )

MiscTypesInChar = GraphConvertLongCheck.Link( LongOutLong , MiscTypes.Port( 'InChar' ) )

MiscTypesInShort = GraphConvertLongCheck.Link( LongOutLong , MiscTypes.Port( 'InShort' ) )

MiscTypesInLong = GraphConvertLongCheck.Link( LongOutLong , MiscTypes.Port( 'InLong' ) )

MiscTypesInFloat = GraphConvertLongCheck.Link( LongOutLong , MiscTypes.Port( 'InFloat' ) )

MiscTypesInDouble = GraphConvertLongCheck.Link( LongOutLong , MiscTypes.Port( 'InDouble' ) )

MiscTypesInObjRef = GraphConvertLongCheck.Link( LongOutLong , MiscTypes.Port( 'InObjRef' ) )

# Creation of Output variables
MiscTypesOutString = MiscTypes.Port( 'OutString' )
MiscTypesOutBool = MiscTypes.Port( 'OutBool' )
MiscTypesOutChar = MiscTypes.Port( 'OutChar' )
MiscTypesOutShort = MiscTypes.Port( 'OutShort' )
MiscTypesOutLong = MiscTypes.Port( 'OutLong' )
MiscTypesOutFloat = MiscTypes.Port( 'OutFloat' )
MiscTypesOutDouble = MiscTypes.Port( 'OutDouble' )
MiscTypesOutObjRef = MiscTypes.Port( 'OutObjRef' )

GraphConvertLongCheck.Run()
GraphConvertLongCheck.DoneW()
GraphConvertLongCheck.PrintPorts()
