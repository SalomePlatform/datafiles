from SuperV import *
import Engines
def FindComponentInstance( ComponentRef ) :
    print "FindComponentInstance",ComponentRef
    AddComponentObjRef = ComponentRef._narrow(Engines.Component)
    print "FindComponentInstance",AddComponentObjRef
    TheContainer = AddComponentObjRef.GetContainerRef()
    print "FindComponentInstance",TheContainer
    TheAddComponentObjRef=TheContainer.find_component_instance( "AddComponent" , 0 )
    print "FindComponentInstance",TheAddComponentObjRef
    return TheAddComponentObjRef

from LifeCycleCORBA import *
def defAddComponent( aContainer , aComponent ) :
    orb = CORBA.ORB_init([], CORBA.ORB_ID)
    lcc = LifeCycleCORBA(orb)
    ComponentRef = lcc.FindOrLoadComponent( aContainer , aComponent )
    return ComponentRef

AddComponent = defAddComponent( 'FactoryServer' , 'AddComponent' )
AddComponent._narrow( Engines.Component ).ping()

ComponentRef = FindComponentInstance( AddComponent )
ComponentRef.ping()



