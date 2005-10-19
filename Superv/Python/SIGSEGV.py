from LifeCycleCORBA import *
orb = CORBA.ORB_init([''], CORBA.ORB_ID)
lcc = LifeCycleCORBA(orb)
import SIGNALSComponent_idl
SIGNALSComponent = lcc.FindOrLoadComponent('FactoryServer','SIGNALSComponent')
SIGNALSComponent.SIGSEGVfunc()
SIGNALSComponent.ping()

