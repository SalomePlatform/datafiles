import salome
orb = salome.CORBA.ORB_init([''], salome.CORBA.ORB_ID)
lcc = salome.LifeCycleCORBA(orb)
import SIGNALSComponent_idl
SIGNALSComponent = lcc.FindOrLoadComponent('FactoryServer','SIGNALSComponent')
SIGNALSComponent.SIGSEGVfunc()
SIGNALSComponent.ping()
