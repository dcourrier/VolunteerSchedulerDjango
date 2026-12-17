from vscode.att.attribute import BooleanAttribute,IntegerAttribute,StringAttribute,NumericStringAttribute,CurrencyAttribute,TimeAttribute,DateAttribute
from django.test import TestCase
from django.utils import timezone
from .test_business_objects import  VSTestBase
from datetime import datetime as DT,timedelta,time

from vscode.base.base import *
from vscode.base.business_objects import *
from vscode.utils.utils import *
from vscode.loader.loaders import *
from vscode.val.vals import ValueTableManager
from vs.models import *  

class ObjectFactoryTests(VSTestBase): 
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
    def test_Organizations(self):
        LoaderManager().load()
        #print('LoaderManager().load() test_Organizations')
        orgs =  list(DbOrganization.objects.order_by('organizationName').values())
        o1 = orgs[0].get('organizationName')
        o2 = orgs[1].get('organizationName')
        assert len(orgs) == 2, 'wrong number of orgs. Expected 2, got ' + str(len(orgs))
        assert o1 == 'System', ' expected "System got ' + str(o1)
        assert o2 == 'Volunteer Scheduler', ' expected "System got ' + str(o2)
        
    def test_Logins(self):
        #print('LoaderManager().load() test_Logins')
        LoaderManager().load()
        org1 = DbOrganization.objects.filter(pk=1).first()
        org2 = DbOrganization.objects.filter(pk=2).first()
        logins1 = list(DbLogin.objects.filter(organization_id=org1.organizationID).values())
        logins2 = list(DbLogin.objects.filter(organization_id=org2.organizationID).values())
        #print(logins1)
        assert org1, 'no organization with pk=1'
        assert org2, 'no organization with pk=2'
        assert len(logins1) == 2, 'wrong count. expected 2, got ' + str(len(logins1))
        assert len(logins2) == 2, 'wrong count. expected 2, got ' + str(len(logins2))
        
    def test_ConfigurationSets(self):
        #print('LoaderManager().load() test_ConfigurationSets')
        LoaderManager().load()
        org1 = DbOrganization.objects.filter(pk=1).first()
        org2 = DbOrganization.objects.filter(pk=2).first()
        sgs1 = list(DbConfigurationSet.objects.filter(organization_id=org1.organizationID).order_by('configurationSetID').all())
        sgs2 = list(DbConfigurationSet.objects.filter(organization_id=org2.organizationID).order_by('configurationSetID').all())
        assert org1, 'no organization with pk=1'
        assert org2, 'no organization with pk=2'
        assert len(sgs1) == 2, 'wrong count. expected 2, got ' + str(len(sgs1))
        assert len(sgs2) == 2, 'wrong count. expected 2, got ' + str(len(sgs2))
        
    def test_ConfigurableProperties(self):
        #print('LoaderManager().load() test_ConfigurableProperties')
        LoaderManager().load()
        LoaderManager().load()
        org1 = DbOrganization.objects.filter(pk=1).first()
        org2 = DbOrganization.objects.filter(pk=2).first()
        assert org1, 'no organization with pk=1'
        assert org2, 'no organization with pk=2'
        css1 = list(DbConfigurationSet.objects.filter(organization_id=org1.organizationID).order_by('configurationSetID').all())
        css2 = list(DbConfigurationSet.objects.filter(organization_id=org2.organizationID).order_by('configurationSetID').all())
        assert len(css1) == 2, 'wrong count. expected 2, got ' + str(len(css1))
        assert len(css2) == 2, 'wrong count. expected 2, got ' + str(len(css2))
        lc11 = len(css1[0].properties.all())
        lc12 = len(css1[1].properties.all())
        lc21 = len(css2[0].properties.all())
        lc22 = len(css2[1].properties.all())
        assert lc11 == 9, 'wrong count. expected 9, got ' + str(lc11)
        assert lc12 == 9, 'wrong count. expected 9, got ' + str(lc11)
        assert lc21 == 9, 'wrong count. expected 9, got ' + str(lc11)
        assert lc22 == 9, 'wrong count. expected 9, got ' + str(lc11)
        
    def test_SecurityGroups(self):
        #print('LoaderManager().load() test_SecurityGroups')
        LoaderManager().load()
        org1 = DbOrganization.objects.filter(pk=1).first()
        org2 = DbOrganization.objects.filter(pk=2).first()
        sgs1 = list(DbSecurityGroup.objects.filter(organization_id=org1.organizationID).values())
        sgs2 = list(DbSecurityGroup.objects.filter(organization_id=org2.organizationID).values())
        assert org1, 'no organization with pk=1'
        assert org2, 'no organization with pk=2'
        assert len(sgs1) == 5, 'wrong count. expected 5, got ' + str(len(sgs1))
        assert len(sgs2) == 5, 'wrong count. expected 5, got ' + str(len(sgs2))
        
    def test_Privileges(self):
        #print('LoaderManager().load() test_Privileges')
        LoaderManager().load()
        privs = list(DbPrivilege.objects.all().values())
        assert privs, 'got no privileges'
        assert len(privs) == 127, 'wrong count. expected 127. got ' + str(len(privs))
        
    def test_SecurityGroupPrivileges(self):
        #print('LoaderManager().load() test_SecurityGroupPrivileges')
        LoaderManager().load()
        org1 = DbOrganization.objects.filter(pk=1).first()
        org2 = DbOrganization.objects.filter(pk=2).first()
        sgs1 = list(DbSecurityGroup.objects.filter(organization_id=org1.organizationID).order_by('securityGroupID').all())
        sgs2 = list(DbSecurityGroup.objects.filter(organization_id=org2.organizationID).order_by('securityGroupID').all())
        assert len(sgs1) == 5, 'wrong count. expected 5, got ' + str(len(sgs1))
        assert len(sgs2) == 5, 'wrong count. expected 5, got ' + str(len(sgs2))
        ca0 = len(sgs1[0].privileges.all())
        ca1 = len(sgs1[1].privileges.all())
        ca2 = len(sgs1[2].privileges.all())
        ca3 = len(sgs1[3].privileges.all())
        ca4 = len(sgs1[4].privileges.all())
        cb0 = len(sgs2[0].privileges.all())
        cb1 = len(sgs2[1].privileges.all())
        cb2 = len(sgs2[2].privileges.all())
        cb3 = len(sgs2[3].privileges.all())
        cb4 = len(sgs2[4].privileges.all())
        '''print(sgs1[0].securityGroupName + ' ' + str(ca0))
        print(sgs1[1].securityGroupName + ' ' + str(ca1))
        print(sgs1[2].securityGroupName + ' ' + str(ca2))
        print(sgs1[3].securityGroupName + ' ' + str(ca3))
        print(sgs1[4].securityGroupName + ' ' + str(ca4))
        print(sgs2[0].securityGroupName + ' ' + str(cb0))
        print(sgs2[1].securityGroupName + ' ' + str(cb1))
        print(sgs2[2].securityGroupName + ' ' + str(cb2))
        print(sgs2[3].securityGroupName + ' ' + str(cb3))
        print(sgs2[4].securityGroupName + ' ' + str(cb4))'''
        assert ca0 == 126, 'expecting 126 got ' + str(ca0)
        assert ca1 == 120, 'expecting 120 got ' + str(ca1)
        assert ca2 == 82, 'expecting 82 got ' + str(ca2)
        assert ca3 == 20, 'expecting 20 got ' + str(ca3)
        assert ca4 == 24, 'expecting 24 got ' + str(ca4)
        assert cb0 == 127, 'expecting 127 got ' + str(cb0)
        assert cb1 == 120, 'expecting 120 got ' + str(cb1)
        assert cb2 == 80, 'expecting 80 got ' + str(cb2)
        assert cb3 == 20, 'expecting 20 got ' + str(cb3)
        assert cb4 == 24, 'expecting 24 got ' + str(cb4)
        
        