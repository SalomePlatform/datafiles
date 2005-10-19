
# Generated python file of Graph GraphConvertStringStringCheck

from SuperV import *
# Graph creation 
GraphConvertStringStringCheck = Graph( 'GraphConvertStringStringCheck' )
GraphConvertStringStringCheck.SetName( 'GraphConvertStringStringCheck' )
GraphConvertStringStringCheck.SetAuthor( 'JR' )
GraphConvertStringStringCheck.SetComment( 'Check conversions of String' )
GraphConvertStringStringCheck.Coords( 0 , 0 )

# Creation of Factory Nodes

MiscTypes = GraphConvertStringStringCheck.FNode( 'TypesCheck' , 'TypesCheck' , 'MiscTypes' )
MiscTypes.SetName( 'MiscTypes' )
MiscTypes.SetAuthor( '' )
MiscTypes.SetContainer( 'localhost/FactoryServer' )
MiscTypes.SetComment( 'MiscTypes from TypesCheck' )
MiscTypes.Coords( 284 , 28 )

# Creation of InLine Nodes
PyStringString = []
PyStringString.append( 'def StringString() : ' )
PyStringString.append( '    string = "The sentence that you are reading cannot be demonstrated" ' )
PyStringString.append( '    return string ' )
PyStringString.append( '' )
StringString = GraphConvertStringStringCheck.INode( 'StringString' , PyStringString )
StringString.OutPort( 'OutString' , 'string' )
StringString.SetName( 'StringString' )
StringString.SetAuthor( 'JR' )
StringString.SetComment( 'InLine Node' )
StringString.Coords( 14 , 114 )

# Creation of Links
StringStringOutString = StringString.Port( 'OutString' )
MiscTypesInString = GraphConvertStringStringCheck.Link( StringStringOutString , MiscTypes.Port( 'InString' ) )

MiscTypesInBool = GraphConvertStringStringCheck.Link( StringStringOutString , MiscTypes.Port( 'InBool' ) )

MiscTypesInChar = GraphConvertStringStringCheck.Link( StringStringOutString , MiscTypes.Port( 'InChar' ) )

MiscTypesInShort = GraphConvertStringStringCheck.Link( StringStringOutString , MiscTypes.Port( 'InShort' ) )

MiscTypesInLong = GraphConvertStringStringCheck.Link( StringStringOutString , MiscTypes.Port( 'InLong' ) )

MiscTypesInFloat = GraphConvertStringStringCheck.Link( StringStringOutString , MiscTypes.Port( 'InFloat' ) )

MiscTypesInDouble = GraphConvertStringStringCheck.Link( StringStringOutString , MiscTypes.Port( 'InDouble' ) )

MiscTypesInObjRef = GraphConvertStringStringCheck.Link( StringStringOutString , MiscTypes.Port( 'InObjRef' ) )

# Creation of Output variables
MiscTypesOutString = MiscTypes.Port( 'OutString' )
MiscTypesOutBool = MiscTypes.Port( 'OutBool' )
MiscTypesOutChar = MiscTypes.Port( 'OutChar' )
MiscTypesOutShort = MiscTypes.Port( 'OutShort' )
MiscTypesOutLong = MiscTypes.Port( 'OutLong' )
MiscTypesOutFloat = MiscTypes.Port( 'OutFloat' )
MiscTypesOutDouble = MiscTypes.Port( 'OutDouble' )
MiscTypesOutObjRef = MiscTypes.Port( 'OutObjRef' )

GraphConvertStringStringCheck.Run()
GraphConvertStringStringCheck.DoneW()
GraphConvertStringStringCheck.PrintPorts()
