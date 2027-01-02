from datetime import datetime as DT
from dateutil.relativedelta import relativedelta
from django.contrib import messages
from django.db import models,IntegrityError,transaction
from django.template.context_processors import request
from email_validator import validate_email, EmailNotValidError
from enum import Enum
from loguru import logger

from vscode.base.base import VSBase
from vscode.base.business_objects import *
from vscode.calc.calc import *
from vscode.comparator.comp import *
from vscode.utils.exceptions import PersistenceException
from vscode.utils.utils import Utils,ValuesHolder,Encrypter
from vscode.val.vals import *


class VSBaseBean(VSBase):
    def __init__(self):
        self.of = ObjectFactory()
         
    def handleException(self, err):
        super().handleException(err)

class SkillCount(VSBase):

    def __init__(self, num=0):
        self.num = num

    def getNum(self):
        return self.num

    def getDisplayString(self):
        result = ''
        if self.num:
            result = str(self.um)
        return result
      

class RequestType(Enum):
    activity = 1
    availability = 2
    event = 3
    household = 4 
    job = 5
    project = 6
    projectResource = 7
    relationship = 8
    report = 9
    resource = 10
    schedule = 11
    subtask =  12
    task = 13
    team = 14
    securityGroup = 15
    subproject =  16
    volunteer = 17
    volunteerSkill = 18
    
    
class RequestParametersHolder():

    def __init__(self, request=None):
        self.activityID = None
        self.availabilityID = None
        self.eventID = None
        self.householdID = None
        self.jobID = None
        self.parentTaskID = None
        self.projectID = None
        self.projectResourceID = None
        self.parentProjectID = None
        self.relationshipID = None
        self.reportID = None
        self.request = None
        self.taskID = None
        self.teamID = None
        self.securityGroupID = None
        self.scheduleID = None
        self.volunteerID = None
        self.volunteerSkillID = None
        self.cameFrom = None
        self.cameFromHome = False
        self.cameFromHousehold = False
        self.cameFromHouseholds = False
        self.request = request
        
    def getActivityID(self):
        return self.activityID

    def setActivityID(self, activityID):
        self.activityID = activityID

    def getReportID(self):
        return self.reportID

    def getCameFrom(self):
        return self.cameFrom

    def setCameFrom(self, cameFrom):
        self.cameFrom = cameFrom

    def setReportID(self, reportID):
        self.reportID = reportID

    def getScheduleID(self):
        return self.scheduleID

    def setScheduleID(self, scheduleID):
        self.scheduleID = scheduleID

    def getSecurityGroupID(self):
        return self.securityGroupID

    def setSecurityGroupID(self, securityGroupID):
        self.securityGroupID = securityGroupID

    def getJobID(self):
        return self.jobID

    def setJobID(self, jobID):
        self.jobID = jobID

    def getRelationshipID(self):
        return self.relationshipID

    def setRelationshipID(self, relationshipID):
        self.relationshipID = relationshipID

    def getTeamID(self):
        return self.teamID

    def setTeamID(self, teamID):
        self.teamID = teamID

    def getAvailabilityID(self):
        return self.availabilityID

    def setAvailabilityID(self, availabilityID):
        self.availabilityID = availabilityID

    def getRequest(self):
        return self.request

    def setRequest(self, request):
        self.request = request

    def getEventID(self):
        return self.eventID


    def setEventID(self, eventID):
        self.eventID = eventID

    def cameFromHouseholds(self):
        return self.cameFromHouseholds

    def setCameFromHouseholds(self, cameFromHouseholds):
        self.cameFromHouseholds = cameFromHouseholds
    
    def cameFromHome(self):
        return self.cameFromHome

    def setCameFromHome(self, cameFromHome):
        self.cameFromHome = cameFromHome

    def cameFromHousehold(self):
        return self.cameFromHousehold

    def setCameFromHousehold(self, cameFromHousehold):
        self.cameFromHousehold = cameFromHousehold

    def getProjectResourceID(self):
        return self.projectResourceID

    def setProjectResourceID(self, projectResourceID):
        self.projectResourceID = projectResourceID

    def getHouseholdID(self):
        return self.householdID

    def setHouseholdID(self, householdID):
        self.householdID = householdID

    def getVolunteerID(self):
        return self.volunteerID

    def getVolunteerSkillID(self):
        return self.volunteerSkillID

    def setVolunteerSkillID(self, volunteerSkillID):
        self.volunteerSkillID = volunteerSkillID

    def setVolunteerID(self, volunteerID):
        self.volunteerID = volunteerID

    def getTaskID(self):
        return self.taskID

    def setTaskID(self, taskID):
        self.taskID = taskID

    def getParentTaskID(self):
        return self.parentTaskID

    def setParentTaskID(self, parentTaskID):
        self.parentTaskID = parentTaskID

    def getProjectID(self):
        return self.projectID

    def setProjectID(self, projectID):
        self.projectID = projectID

    def getParentProjectID(self):
        return self.parentProjectID

    def setParentProjectID(self, parentProjectID):
        self.parentProjectID = parentProjectID


    def toString(self):
        result = "?dummy=x"
        if (Utils.isNumeric(self.householdID)):
            result += ("&householdID=" + self.householdID)
    
        if (Utils.isNumeric(self.parentTaskID)):
            result += ("&parentTaskID=" + self.parentTaskID)
    
        if (Utils.isNumeric(self.projectID)):
            result += ("&projectID=" + self.projectID)
    
        if (Utils.isNumeric(self.projectResourceID)):
            result += ("&projectResourceID=" + self.projectResourceID)
    
        if (Utils.isNumeric(self.parentProjectID)):
            result += ("&parentProjectID=" + self.parentProjectID)
    
        if (Utils.isNumeric(self.taskID)):
            result += ("&taskID=" + self.taskID)
    
        if (Utils.isNumeric(self.volunteerID)):
            result += ("&volunteerID=" + self.volunteerID)
    
        if (Utils.isNumeric(self.volunteerSkillID)):
            result += ("&volunteerSkillID=" + self.volunteerSkillID)
    
        if (Utils.isNumeric(self.eventID)):
            result += ("&eventID=" + self.eventID)
    
        result += ("&cameFromHome=" + str(self.cameFromHome))
        result += ("&cameFromHousehold=" + str(self.cameFromHousehold))
        result += ("&cameFromHouseholds=" + str(self.cameFromHouseholds))
        return result


class Menu():
    ASSIGNMENTS = "vs/assignments.html"
    EVENTS = "vs/events.html"
    HOME = "vs/home.html"
    HOME_BEAN = "vs/home"
    HOUSEHOLDS = "vs/households.html"
    LOCATIONS = "vs/locations.html"
    LOCATIONS_BEAN = "vs/locations"
    LOGIN = 'vs/login.html'
    LOGINS_BEAN = 'vs/logins'
    PASSWORD_CHANGE = "/passwordChange.html"
    ORGANIZATIONS = "vs/organizations.html"
    ORGANIZATIONS_BEAN = "/vs/organizations"
    PROJECTS = "vs/projects.html"
    PROJECTS_BEAN = "vs/projects"
    RESOURCES = "vs/resources.html"
    RESOURCES_BEAN = "vs/resources"
    REPORTS = "vs/reports.html"
    SELECT_ORG = "vs/selectOrg.html"
    SCHEDULES = "vs/schedules.html"
    SECURITY_GROUPS = "vs/securityGroups.html"
    SKILLS = "vs/skills.html"
    SKILLS_BEAN = "vs/skills"
    UTILITIES = "vs/utilities.html"
    VOLUNTEER_HOME = "vs/volunteerHome.html"
    VOLUNTEER_AVAILABILITY = "vs/volunteerAvailability.html"
    VOLUNTEER_EVENT_PREFERENCE = "vs/volunteerEventPreferences.html"
    VOLUNTEER_JOB_ASSIGNMENTS = "vs/volunteerJobAssignments.html"
    VOLUNTEER_RELATIONSHIPS = "vs/volunteerRelationships.html"
    VOLUNTEERS = "vs/volunteers.html"

    
class SessionData(VSBaseBean):

    _instance = None
    
    def __new__(cls):
        if not hasattr(cls, 'inst'):
            cls.inst = super().__new__(cls)
        return cls.inst

    def __init__(self):
        super().__init__()
        #print('sessionData __init__')
        if not self.of:
            super().of = ObjectFactory()
        if not hasattr(self, 'initialized'):
            self._initialProjectStatus = None
            self.currentLogin = None
            self.currentLoginPrivileges = []
            self.eventNavigator = []
            self.households = []
            self.loginStatuses = []
            self.orgs = []
            self.privileges = []
            self.projectNavigator = []
            self.projectStatuses = []
            self.recurrenceTypes = []
            self.securityGroupIDs = []
            self.securityGroups = []
            self.skillCounts = []
            self.skillRelationshipTypes = []
            self.taskNavigator = []
            self.taskStatuses = []
            self.volunteerNavigator = []
            self.volunteerRelationshipTypes = []
            self.volunteers = []
            self.activityError = False
            self.activityID = None
            self.autoclicked = None
            self.availabilityID = None
            self.cameFrom = None
            self.cameFromHome = False
            self.cameFromHousehold = False
            self.cameFromHouseholds = False
            self.cameFromSchedule = False
            self.cameFromVolunteer = False
            self.context = None
            self.currentLogin = None
            self.defaultTaskStatus = None
            self.emailError = False
            self.error = None
            self.errorMessage = None
            self.eventID = None
            self.householdID = None
            self.ID = None
            self.initialized = False
            self.initialProjectStatus = None
            self.jobID = None
            self.locationID = None
            self.loginID = None
            self.loginLevel = 10000
            self.oid = None
            self.organization = None
            self.organizationForDetailsID = None
            self.organizationID = None
            self.parentProjectID = None
            self.parentTaskID = None
            self.projectError = False
            self.projectID = None
            self.projectResourceID = None
            self.readyStatus = None
            self.relationshipID = None
            self.reportID = None
            self.resetStatus = None
            self.resourceError = False
            self.resourceID = None
            self.scheduleID = None
            self.securityGroupID = None
            self.skillError = False
            self.skillID = None
            self.skillRelationshipID = None
            self.subTaskError = False
            self.taskError = False
            self.taskID = None
            self.teamError = False
            self.teamID = None
            self.userSecurityGroup = None
            self.volunteerError = False
            self.volunteerID = None
            self.volunteerSkillID = None
            self.init0()
            self.initialized = True
            #print('sessionData __init__ did stuff')

    def __str__(self):
        result = 'SessionData {currentLogin: '
        result += str(self.currentLogin)
        result += '}'
        return result
        
    def init0(self):
        try:
            self.resetStatus = ValueTableManager().getValue(table='LoginStatus', key=LoginStatus.STATUS_RESET)
        except Exception as e:
            super().handleException(e)
        try:
            self.readyStatus = ValueTableManager().getValue(table='LoginStatus', key=LoginStatus.STATUS_READY)
        except Exception as e:
            super().handleException(e)

        self._loadPrivileges()
        if not self.organization:
            self.init1()
        if self.organization:
            self.init2()
            self.loadHouseholds()
            self.loadVolunteers()
    
    def init1(self):
        try:
            for org in self.of.getOrganizations(dbo=True):
                #print(org)
                if org.organizationName.lower() == "system":
                    continue
                #print('got an org')
                self.orgs.append(org)            
            if len(self.orgs) == 1:
                self.organization = Organization(self.orgs[0])
        except Exception as e:
            self.handleException(e)
        
    def init2(self):
        try:
            for sg in self.of.getSecurityGroups(self.getOrganization()):
                self.securityGroups.append(sg)
            if len(self.securityGroups) > 1:
                Collections.sort(self.securityGroups, SecurityGroupComparator())
        except Exception as e:
            self.handleException(e)

    def loadHouseholds(self): 
        try: 
            for obj in self.of.getHouseholds(org=self.getOrganization()):
                self.households.append(obj)
            
        except Exception as e:
            self.handleException(e)
        
    def loadVolunteers(self): 
        try: 
            for obj in self.of.getVolunteers(org=self.getOrganization()):
                self.volunteers.append(obj)
        except Exception as e: 
            super().handleException(e)

    
    def _loadPrivileges(self):
        try:
            self.volunteerRelationshipTypes.extend(self.of.getRelationshipTypes())
            Collections.sort(self.volunteerRelationshipTypes, RelationshipTypeComparator())
        except PersistenceException as pe:
            self.handleException(pe)
        try:
            self.skillRelationshipTypes.extend(self.of.getSkillRelationshipTypes())
        except PersistenceException as pe:
            self.handleException(pe)
        try:
            self.recurrenceTypes.extend(self.of.getRecurrenceTypes())
            Collections.sort(self.recurrenceTypes, RecurrenceTypeComparator())
        except PersistenceException as pe:
            self.handleException(pe)
        try:
            self.loginStatuses.extend(self.of.getLoginStatuses())
            Collections.sort(self.loginStatuses, LoginStatusComparator())
        except Exception as e:
            self.handleException(e)
        try:
            needDefaultStatus = True
            for obj in self.of.getObjects(ProjectStatus):
                if needDefaultStatus:
                    self.initialProjectStatus = obj
                    needDefaultStatus = False
                self.projectStatuses.append(obj)
            needDefaultStatus = True
            for stat in self.of.getObjects(TaskStatus):
                if needDefaultStatus:
                    self.defaultTaskStatus = stat
                    needDefaultStatus = False
                self.taskStatuses.append(stat)            
        except Exception as e:
            self.handleException(e)
        loop = 1
        for loop in range(15):
            self.skillCounts.append(SkillCount(loop))

    def getLoginLevel(self):
        return self.loginLevel
    
    def setLoginLevel(self, loginLevel):
        self.loginLevel = loginLevel
    
    def getSecurityGroups(self):
        return self.securityGroups
    
    def setSecurityGroups(self, securityGroups):
        self.securityGroups = securityGroups
    
    def getInitialProjectStatus(self):
        return self.initialProjectStatus
    
    def setInitialProjectStatus(self, initialProjectStatus):
        self.initialProjectStatus = initialProjectStatus

    def clearCache(self):
        self.eventNavigator.clear()
        self.projectNavigator.clear()
        self.taskNavigator.clear()
        self.volunteerNavigator.clear()
    
    def getEventNavigator(self):
        return self.eventNavigator
    
    def getVolunteerNavigator(self):
        return self.volunteerNavigator
    
    def cameFromSchedule(self):
        return self.cameFromSchedule
    
    def setCameFromSchedule(self, cameFromSchedule):
        self.cameFromSchedule = cameFromSchedule
    
    def cameFromVolunteer(self):
        return self.cameFromVolunteer
    
    def setCameFromVolunteer(self, cameFromVolunteer):
        self.cameFromVolunteer = cameFromVolunteer
    
    def pull(self, typ, remove=False):
        result = None
        stack = None
        match typ:
            case RequestType.event:
                stack = self.eventNavigator
            case RequestType.job:
                stack = self.eventNavigator
            case RequestType.report:
                stack = self.eventNavigator
            case RequestType.schedule:
                stack = self.eventNavigator
            case RequestType.resource:
                stack = self.eventNavigator
            case RequestType.project:
                stack = self.projectNavigator
            case RequestType.activity:
                stack = self.projectNavigator
            case RequestType.projectResource:
                stack = self.projectNavigator
            case RequestType.subproject:
                stack = self.projectNavigator
            case RequestType.task:
                stack = self.taskNavigator
            case RequestType.team:
                stack = self.taskNavigator
            case RequestType.subtask:
                stack = self.taskNavigator
            case RequestType.availability:
                stack = self.volunteerNavigator
            case RequestType.household:
                stack = self.volunteerNavigator
            case RequestType.relationship:
                stack = self.volunteerNavigator
            case RequestType.securityGroup:
                stack = self.volunteerNavigator
            case RequestType.volunteer:
                stack = self.volunteerNavigator
            case RequestType.volunteerSkill:
                stack = self.volunteerNavigator
            case _:
                try:
                    raise Exception("type \"" + typ + "\" is not valid")
                except Exception as e:
                    self.handleException(e)
        if stack  and len(stack) > 0:
            result = stack[len(stack) - 1]
            if remove:
                stack.pop()
        return result
    
    def getProjectId(self):
        return self.projectId
    
    def setProjectId(self, projectId):
        self.projectID = projectId
    
    def getSecurityGroupIDs(self):
        return self.securityGroupIDs
    
    def setSecurityGroupIDs(self, securityGroupIDs):
        self.securityGroupIDs = securityGroupIDs    

    def getLoginId(self):
        return self.loginID
    
    def setLoginId(self, loginId):
        self.loginID = loginId
    
    def getResourceId(self):
        return self.resourceId
    
    def setResourceId(self, resourceId):
        self.resourceID = resourceId
    
    def getLocationId(self):
        return self.locationId
    
    def setLocationId(self, locationId):
        self.locationID = locationId
    
    def getSecurityGroupId(self):
        return self.securityGroupId
    
    def getOrganizationForDetailsId(self):
        return self.organizationForDetailsId
    
    def setOrganizationForDetailsId(self, organizationForDetailsId):
        self.organizationForDetailsID = organizationForDetailsId
    
    def getHouseholdId(self):
        return self.householdId
    
    def setHouseholdId(self, householdId):
        self.householdID = householdId
    
    def getSkillRelationshipId(self):
        return self.skillRelationshipId
    
    def setSkillRelationshipId(self, skillRelationshipId):
        self.skillRelationshipID = skillRelationshipId
    
    def setSecurityGroupId(self, securityGroupId):
        self.securityGroupID = securityGroupId
    
    def getSkillId(self):
        return self.skillId
    
    def setSkillId(self, skillId):
        self.skillID = skillId
    
    def getSkillRelationshipTypes(self):
        return self.skillRelationshipTypes
    
    def addSecurityGroup(self, sg):
        if sg and not self.securityGroups.contains(sg):
            self.securityGroups.append(sg)
            if len(self.securityGroups) > 0:
                Collections.sort(self.securityGroups, SecurityGroupComparator())
      
    def getLoginPrivileges(self, li):
        result = []
        if li and isinstance(li, Login):
            if li.isAdmin():
                result = self.privileges
            else:
                for sg in li.getSecurityGroups():
                    for priv in sg.getPrivileges():
                        if result.contains(priv):
                            continue
                        result.append(priv)
            if len(result) > 1:
                Collections.sort(result, PrivilegeComparator())
        return result
    
    def loadPrivileges(self):
        try:
            self.privileges.extend(self.of.getPrivileges())      
        except Exception as pe:
            self.handleException(pe)
        
    def getVolunteerRelationshipTypes(self):
        return self.volunteerRelationshipTypes
    
    def getLoginStatuses(self):
        return self.loginStatuses
    
    def getOrganization(self):
        return self.organization
    
    def setOrganization(self, organization):
        self.organization = organization
    
    def getOrganizationId(self):
        return self.organization.getOrganizationID()
    
    def getOrgs(self):
        return self.orgs
    
    def getRecurrenceTypes(self):
        return self.recurrenceTypes
    
    def getSkillCounts(self):
        return self.skillCounts

    def setSkillCounts(self, skillCounts):
        self.skillCounts = skillCounts
    
    def getCurrentLogin(self):
        return self.currentLogin
    
    def setCurrentLogin(self, li):
        #print('set ' + str(li))
        self.currentLogin = li
        mn = 10000
        for sg in li.getSecurityGroups():
            level = sg.level
            if level < mn:
                mn = level
        self.loginLevel = mn
    
    def setProjectStatuses(self, projectStatuses):
        self.projectStatuses = projectStatuses
    
    def setTaskStatuses(self, taskStatuses):
        self.taskStatuses = taskStatuses
    
    def getDefaultTaskStatus(self):
        return self.defaultTaskStatus
    
    def getProjectStatuses(self):
        return self.projectStatuses
    
    def getTaskStatuses(self):
        return self.taskStatuses
    
    def addEventParam(self, rph):
        if rph:
            self.eventNavigator.append(rph)
        
    def addProjectParam(self, rph):
        if rph:
            self.projectNavigator.append(rph)
        
    def addTaskParam(self, rph):
        if rph:
            self.taskNavigator.append(rph)
        
    def getEventParam(self):
        return self.eventNavigator.pop()
    
    def getTaskParam(self):
        return self.taskNavigator.pop()
    
    def addVolunteerParam(self, rph):
        if rph:
            self.volunteerNavigator.append(rph)
        
    def getVolunteerParam(self):
        return self.volunteerNavigator.pop()
    
    def getPreviousProjectID(self, currentId):
        result = None
        while True:
            rph = self.projectNavigator[-1] if self.projectNavigator else None
            if not rph:
                break 
            if not rph.getProjectID()\
                    or self.projectID == rph.getProjectID():
                self.projectNavigator.pop()
            else:
                break            
            if (self.projectNavigator.empty()):
                break
        if self.projectNavigator:
            rph = self.projectNavigator.pop()
            result = str(rph.getProjectID())        
        return result
    
    def getPreviousTaskID(self):
        result = None
        if self.taskNavigator:
            rph = self.taskNavigator.pop()
            result = str(rph.getTaskID())        
        return result

        
class  SessionDataBean(VSBaseBean):
    
    def __init__(self, request):
        super().__init__()
        self.sessionData = SessionData()
        self.sessionData.request = request
        self.sessionData.session = request.session
        self.sessionData.valid = True
                
    def validateDateField(self, value, field):
        self.sessionData.valid = True
        err = False
        if value and isinstance(value, str): 
            s = str(value)
            if len(s) != 10:
                err = True
            else:
                try:
                    DT.strptime(s)
                except:
                    err = True
                    result = False
        else:
            err = True
        if err:
            messages.error(self.sessionData.request, field + " must be formatted mm/dd/yyyy")
        return result

    def setValidarg(self, arg):
        if isinstance(arg, bool):
            self.sessionData.valid = arg
        else:
            self.sessionData.valid = False 
            
    def getandClearMessages(self, request):
        result = messages.get_messages(request)
        for _ in messages.get_messages(request):
            pass
        return result
        
    def getInitialProjectStatus(self):
        if not self.sessionData._initialProjectStatus:
            try:
                objs = self.of.getObjects(ProjectStatus)
                for ps in objs:
                    if ps.getProjectStatusType() == ProjectStatus.DEFINED:
                        self.sessionData._initialProjectStatus = ps
                        break
            except Exception as e:
                super().handleException(e)
        return self.sessionData._initialProjectStatus

    def isValidTimetimeString(self, timeString):
        result = True
        try:
            DT.strptime(timeString, "%H:%M:%S")
        except:
            try:
                DT.strptime(timeString, "%H:%M") 
            except:
                result = False
        return result
   
    def isValidDatedateStr(self, dateStr, fmt='%/-%d/%Y'):
        result = True
        try:
            DT.strptime(dateStr, fmt)
        except:
            result = False    
        return result
    
    def isValidEmailAddress(self, email):
        result = True
        try:
            validate_email(email, check_deliverability=False)
        except EmailNotValidError:
            #logger.opt(exception=True).debug(e)
            result = False
        return result
    
    def isValidNumericString(self, s):    
        try:
            float(s)
            return True
        except ValueError:
            return False

    def getTeamID(self):
        return self.sessionData.teamID
    
    def setTeamID(self, teamID): 
        self.sessionData.teamID = teamID
    
    def getJobID(self): 
        return self.sessionData.jobID
    
    def setJobID(self, jobID): 
        self.sessionData.jobID = jobID
    
    def getHouseholds(self): 
        return self.sessionData.households
    
    def setHouseholds(self, households): 
        self.sessionData.households = households
    
    def getVolunteers(self): 
        return self.sessionData.volunteers
    
    def setVolunteers(self, volunteers): 
        self.sessionData.volunteers = volunteers
    
    def isActivityError(self): 
        return self.sessionData.activityError

    def setActivityErrora(self, activityError): 
        self.sessionData.activityError = activityError
    
    def isResourceError(self): 
        return self.sessionData.resourceError
    
    def getRelationshipID(self): 
        return self.sessionData.relationshipID
    
    def setRelationshipID(self, relationshipID): 
        self.sessionData.relationshipID = relationshipID
    
    def getReportID(self): 
        return self.sessionData.reportID
    
    def setReportID(self, reportID): 
        self.sessionData.reportID = reportID
    
    def setResourceError(self, resourceError): 
        self.sessionData.resourceError = resourceError
    
    def isSkillError(self): 
        return self.sessionData.skillError
    
    def setSkillError(self, skillError): 
        self.sessionData.skillError = skillError

    def isSubTaskError(self): 
        return self.sessionData.subTaskError

    def setSubTaskError(self, subTaskError): 
        self.sessionData.subTaskError = subTaskError
    
    def isTaskError(self): 
        return self.sessionData.taskError
    
    def setTaskError(self, taskError): 
        self.sessionData.taskError = taskError
    
    def isTeamError(self): 
        return self.sessionData.teamError

    def setTeamError(self, teamError): 
        self.sessionData.teamError = teamError

    def isVolunteerError(self): 
        return self.sessionData.volunteerError
    
    def setVolunteerError(self, volunteerError): 
        self.sessionData.volunteerError = volunteerError

    def isError(self): 
        return self.sessionData.error

    def setError(self, error): 
        self.sessionData.error = error
    
    def getErrorMessage(self): 
        return self.sessionData.errorMessage
    
    def setErrorMessage(self, errorMessage): 
        self.sessionData.errorMessage = errorMessage

    def saveRequestParameters(self, request, requestType=None): 
        self.sessionData.householdID = request.POST.get("householdID")
        self.sessionData.ID = request.POST.get("id")
        self.sessionData.activityID = request.POST.get("activityID")
        self.sessionData.availabilityID = request.POST.get("availabilityID")
        self.sessionData.eventID = request.POST.get("eventID")
        self.sessionData.jobID = request.POST.get("jobID")
        self.sessionData.parentTaskID = request.POST.get("parentTaskID")
        self.sessionData.parentProjectID = request.POST.get("parentProjectID")
        self.sessionData.projectID = request.POST.get("projectID")
        self.sessionData.projectResourceID = request.POST.get("projectResourceID")
        self.sessionData.relationshipID = request.POST.get("relationshipID")
        self.sessionData.reportID = request.POST.get("reportID")
        self.sessionData.securityGroupID = request.POST.get("securityGroupID")
        self.sessionData.scheduleID = request.POST.get("scheduleID")
        self.sessionData.taskID = request.POST.get("taskID")
        self.sessionData.teamID = request.POST.get("teamID")
        self.sessionData.volunteerID = request.POST.get("volunteerID")
        self.sessionData.volunteerSkillID = request.POST.get("volunteerSkillID")
        self.sessionData.cameFromHome = request.POST.get("cameFromHome")
        self.sessionData.cameFromHousehold = request.POST.get("cameFromHousehold")
        self.sessionData.cameFromHouseholds = request.POST.get("cameFromHouseholds")
        s2 = request.POST.get("cameFrom")
        rph = RequestParametersHolder(self.sessionData.getRequestURL(request))
        if Utils.isNotBlank(s2): 
            rph.setCameFrom(s2)
        if self.sessionData.ID or self.sessionData.activityID or self.sessionData.availabilityID or self.sessionData.householdID\
         or self.sessionData.jobID or self.sessionData.parentProjectID\
            or self.sessionData.parentTaskID or self.sessionData.projectID or self.sessionData.projectResourceID or self.sessionData.relationshipID\
            or self.sessionData.reportID or self.sessionData.securityGroupID\
            or self.sessionData.scheduleID or self.sessionData.taskID or self.sessionData.teamID or self.sessionData.volunteerID or self.sessionData.volunteerSkillID\
            or self.sessionData.cameFromHome or self.sessionData.cameFromHousehold or self.sessionData.cameFromHouseholds\
            or Utils.notBlank(s2):
                match requestType:
                    case RequestType.availability:
                        if Utils.isBlank(self.sessionData.availabilityID): 
                            self.sessionData.availabilityID = id
                        self._populateRPH(rph)
                        self.sessionData.addVolunteerParam(rph)
                    case RequestType.event:
                        if Utils.isBlank(self.sessionData.eventID):
                            self.sessionData.eventID = id
                        self._populateRPH(rph)
                        self.sessionData.addEventParam(rph)
                    case RequestType.household:
                        if Utils.isBlank(self.sessionData.householdID): 
                            self.sessionData.householdID = id
                        self._populateRPH(rph)
                        self.sessionData.addVolunteerParam(rph)
                    case RequestType.job:
                        if Utils.isBlank(self.sessionData.jobID): 
                            self.sessionData.jobID = id
                        self._populateRPH(rph)
                        self.sessionData.addEventParam(rph)
                    case RequestType.relationship:
                        if Utils.isBlank(self.sessionData.relationshipID): 
                            self.sessionData.relationshipID = id
                        self._populateRPH(rph)
                        self.sessionData.addVolunteerParam(rph)
                    case RequestType.report:
                        if Utils.isBlank(self.sessionData.reportID):
                            self.sessionData.reportID = id
                        self._populateRPH(rph)
                        self.sessionData.addEventParam(rph)
                    case RequestType.securityGroup:
                        if Utils.isBlank(self.sessionData.securityGroupID): 
                            self.sessionData.securityGroupID = id
                        self._populateRPH(rph)
                        self.sessionData.addVolunteerParam(rph)
                    case RequestType.schedule:
                        if Utils.isBlank(self.sessionData.scheduleID): 
                            self.sessionData.scheduleID = id
                        self._populateRPH(rph)
                        self.sessionData.addEventParam(rph)
                    case RequestType.volunteerSkill:
                        if Utils.isBlank(self.sessionData.volunteerSkillID): 
                            self.sessionData.volunteerSkillID = id
                        self._populateRPH(rph)
                        self.sessionData.addVolunteerParam(rph)
                    case RequestType.project:
                        if Utils.isBlank(self.sessionData.projectID):
                            self.sessionData.projectID = id
                        self._populateRPH(rph)
                        self.sessionData.addProjectParam(rph)
                    case RequestType.activity:
                        if Utils.isBlank(self.sessionData.activityID): 
                            self.sessionData.activityID = id
                        self._populateRPH(rph)
                        self.sessionData.addProjectParam(rph)
                    case RequestType.projectResource:
                        if Utils.isBlank(self.sessionData.projectResourceID): 
                            self.sessionData.projectResourceID = id
                        self._populateRPH(rph)
                        self.sessionData.addProjectParam(rph)
                    case RequestType.task:
                        if Utils.isBlank(self.sessionData.taskID): 
                            self.sessionData.taskID = id
                        self._populateRPH(rph)
                        self.sessionData.addTaskParam(rph)
                    case RequestType.team:
                        if Utils.isBlank(self.sessionData.teamID): 
                            self.sessionData.teamID = id
                        self._populateRPH(rph)
                        self.sessionData.addTaskParam(rph)
                    case RequestType.volunteer:
                        if Utils.isBlank(self.sessionData.volunteerID): 
                            self.sessionData.volunteerID = id
                        self._populateRPH(rph)
                        self.sessionData.addVolunteerParam(rph)
                    case _:
                        self.sessionData.projectID = id
                        self._populateRPH(rph)
                        self.sessionData.addProjectParam(rph)

    def _populateRPH(self, rph): 
        rph.setActivityID(self.sessionData.activityID)
        rph.setAvailabilityID(self.sessionData.availabilityID)
        rph.setEventID(self.sessionData.eventID)
        rph.setHouseholdID(self.sessionData.householdID)
        rph.setJobID(self.sessionData.jobID)
        rph.setParentProjectID(self.sessionData.parentProjectID)
        rph.setParentTaskID(self.sessionData.parentTaskID)
        rph.setProjectID(self.sessionData.projectID)
        rph.setProjectResourceID(self.sessionData.projectResourceID)
        rph.setRelationshipID(self.sessionData.relationshipID)
        rph.setReportID(self.sessionData.reportID)
        rph.setSecurityGroupID(self.sessionData.securityGroupID)
        rph.setScheduleID(self.sessionData.scheduleID)
        rph.setTaskID(self.sessionData.taskID)
        rph.setTeamID(self.sessionData.teamID)
        rph.setVolunteerID(self.sessionData.volunteerID)
        rph.setVolunteerSkillID(self.sessionData.volunteerSkillID)
        rph.setCameFromHome(self.sessionData.cameFromHome)
        rph.setCameFromHousehold(self.sessionData.cameFromHousehold)
        rph.setCameFromHouseholds(self.sessionData.cameFromHouseholds)
    
    def peek(self, requestType): 
        result = None
        match requestType: 
            case RequestType.project:
                result = self.sessionData.pull(RequestType.project, False)
            case RequestType.task:
                result = self.sessionData.pull(RequestType.task, False)
            case _:
                pass        
        return result
    

    def pop(self, typ): 
        result = None
        match typ:
            case RequestType.project:
                result = self.sessionData.pull(RequestType.project, True)
            case RequestType.task:
                result = self.sessionData.pull(RequestType.task, True)
            case _:
                pass        
        return result
    

    def clearErrors(self): 
        self.sessionData.projectError = False
        self.sessionData.activityError = False
        self.sessionData.resourceError = False
        self.sessionData.skillError = False
        self.sessionData.subTaskError = False
        self.sessionData.taskError = False
        self.sessionData.teamError = False
        self.sessionData.volunteerError = False
        self.sessionData.error = False
        self.sessionData.errorMessage = ""
    

    def getRequestProjectID(self, request): 
        result = request.POST.get("projectId")
        if Utils.isBlank(result):
            result = request.POST.get("id")        
        return result

    def isProjectError(self):
        return self.sessionData.projectError

    def setProjectError(self, projectError): 
        self.sessionData.projectError = projectError

    def getCurrentLoginId(self):
        result = None
        li = self.sessionData.getCurrentLogin()
        if li:
            if isinstance(li, DbLogin):
                result = li.loginID
            else:
                result = li.getLoginID()
        return result
    
    def getNewTeam(self):
        org = self.sessionData.getOrganization 
        dbt = DbTeam()
        dbt.organization = org.myDb
        result = Team(dbt)
        li = self.sessionData.getCurrentLogin()
        lID = li.getLoginID()
        try:
            result.setObjectID("x" + str(DT.now()))
            result.setTeamCreateDate(DT.now())
            result.setTeamUpdateDate(DT.now())
            result.setTeamCreateUser(lID)
            result.setTeamUpdateUser(lID)
        except InvalidAttributeValueException as unlikely: 
            super().handleException(unlikely)        
        return result    

    def getTaskWithNameInProject(self, name, project): 
        result = None
        if name and project and project.getProjectID(): 
            result = self.of.getTaskWithNameInProject(name, project)
        return result
    
    def getCameFrom(self):
        if not self.sessionData.cameFrom:
            self.sessionData.cameFrom = self.getRequest().POST.get("cameFrom")
        return self.sessionData.cameFrom
    
    def setCameFrom(self, cameFrm): 
        self.sessionData.cameFrom = cameFrm
    
    def isAutoclicked(self): 
        return self.sessionData.autoclicked
    
    def autoClick(self): 
        self.sessionData.autoclicked = not self.sessionData.autoclicked
        return str(self.sessionData.autoclicked)
    
    def setAutoclicked(self, autoclicked):
        self.sessionData.autoclicked = autoclicked

    def handleException(self, e):
        self.clearErrors()
        self.sessionData.error = True
        self.sessionData.cameFrom = ""
        super().handleException(e)
        self._sendErrorMail(e)
        
    def now(self): 
        return DT.now()
    
    def _sendErrorMail(self, e): 
        pass
    
    def getDeletedOrganizationProjects(self, org): 
        return self.of.getDeletedOrganizationProjects()

    def getDeletedTasks(self):
        return self.of.getDeletedTasks() 
        
    def getDeletedTeams(self, org): 
        return self.of.getDeletedTeams(org)
    

    def getProjectsInOrganization(self, org):
        return self.of.getProjectsInOrganization(org)

    def isVolunteer(self): 
        li = self.sessionData.getCurrentLogin()
        return AuthorizationManager.isVolunteerUser(li)

    def encrypt(self, s):
        return Encrypter().encrypt(s)
    
    def decrypt(self, s):
        return Encrypter().decrypt(s)
    
    def getSession(self): 
        return self.request.getSession()
    
    def getRequest(self):
        return self.request

    def getRequestURL(self, request): 
        return request.build_absolute_uri()

    def validateErr(self, errs): 
        result = "<table align='center'>"
        for s in errs:
            result += "<tr><td>"
            result += str(s)
            result += "</td></tr>"        
        result += "</table>"
        return result    

    def getSelecterPair(self, 
        leftTitle,
        rightTitle,
        buttonLabel,
        items,
        target): 
        now = DT.now().strftime("%m/%d/%Y")
        result = "<form action='"\
                + str(target)\
                + "'>\n"\
                + "<table align='center'><table align='center'><th>"\
                + str(leftTitle)\
                + "</th>"\
                + "<tr><td><select name='>"\
                + str(leftTitle)\
                + "' id='"\
                + str(leftTitle)\
                + now\
                + "' onchange='moveRight()' "\
                + "onfocus='self.sessionData.selectedIndex = -1'>"
        for vsp in items: 
            result += ("\n<option value='>"\
                    + str(vsp.getID())\
                    + "'>"\
                    + str(vsp)\
                    + "</option>"\
                    + "\n</select>")
        result += ("</td><td>"
                + "</tr>"\
                + "<tr><td>"\
                + "<input type='button' value='"\
                + str(buttonLabel)\
                + "'>"\
                + "</td></tr>"\
                + "</table></form>")
        return result

    def multiColumnTableRows (self,
                                title=None,
                                size=1,
                                height=400,
                                items=[],
                                dest=None,
                                color=False,
                                extra=None,
                                style='listTable'): 
        result = ""
        if items: 
            index = 0
            sb =  "<table align='center'><th align='center'"
            if color:
                sb += " class=''>"
            else: 
                sb += "><h2>"            
            sb += str(title)
            if not color: 
                sb += "</h2>"            
            sb += "</th>\n</table>\n"
            sb += "<div style='overflow-y: auto"
            sb += "height: "
            sb += str(height)
            sb += "px'>\n<table class='listTable' border=1>\n<tr>"
            #print('style ' + str(style))
            for vsp in items: 
                if index % size == 0 and index > 0: 
                    sb += "</tr><tr>\n"
                index += 1
                try:
                    sb += "<td "
                    if style and isinstance(style, str): 
                        sb += str(style)
                    sb += ">"
                except: 
                    sb += "<td class='listTable'>"                
                if Utils.isNotBlank(dest):
                    sb += "<a "
                    if style and isinstance(style, str):
                        sb += style                    
                    if extra: 
                        sb += str(extra)
                    sb += " href='"
                    sb += dest
                    if Utils.contains(dest, "?"): 
                        sb += "&id="
                    else: 
                        sb += "?id="
                    if isinstance(vsp,models.Model):
                        sb += str(vsp.pk)
                    else:                    
                        sb += str(vsp.getID())
                    if vsp.hasQuantity(): 
                        sb += "&qty="
                        sb += str(vsp.getQuantity())
                    sb += "'>"
                        
                sb += str(vsp)
                if Utils.isNotBlank(dest): 
                    sb += "</a>"
                sb += "</td>\n"
            sb += "</tr>\n</table>"
            sb += "</div>"
            result = sb        
        return result
    

    def multiColumnTableRows2 (self,
                                title=None,
                                size=1,
                                height=400,
                                items=[],
                                dest=None,
                                color=False,
                                extra=None,
                                style='class=listTable'): 
        result = ""
        mod = 0
        if items:
            itemCount = len(items)
            columnCount = itemCount
            if itemCount > size:
                columnCount = size
                mod = itemCount % size  
            index = 0
            sb = '<div '
            sb += style
            sb += '>\n'
            sb +=  "<table class='listTable'>"
            sb += "<th class='autoscroll'"
            if columnCount > 1:
                sb += " colspan='"
                sb += str(columnCount)
                sb += "'"
            sb += ">"            
            sb += str(title)
            sb += "</th>\n"
            sb += "<tr>"
            #print('style ' + str(style))
            for vsp in items: 
                if index % size == 0 and index > 0: 
                    sb += "</tr><tr>\n"
                index += 1
                try:
                    sb += "<td "
                    if style and isinstance(style, str): 
                        sb += str(style)
                    sb += ">"
                except: 
                    sb += "<td class='listTable'>"                
                if Utils.isNotBlank(dest):
                    sb += "<a "
                    if style and isinstance(style, str):
                        sb += style                    
                    if extra: 
                        sb += str(extra)
                    sb += " href='"
                    sb += dest
                    if Utils.contains(dest, "?"): 
                        sb += "&id="
                    else: 
                        sb += "?id="
                    if isinstance(vsp,models.Model):
                        sb += str(vsp.pk)
                    else:                    
                        sb += str(vsp.getID())
                    if vsp.hasQuantity(): 
                        sb += "&qty="
                        sb += str(vsp.getQuantity())
                    sb += "'>"
                sb += str(vsp)
                if Utils.isNotBlank(dest): 
                    sb += "</a>"
                sb += "</td>\n"
            if mod:
                sb += "<td colspan='500'/>"
            sb += "</tr>\n</table>"
            sb += "</div>"
            result = sb        
        return result
    
    def createNewLogin(self, vol, admLoginId): 
        name = vol.getVolunteerName()
        strippedName = name.strip().replace(" ", '')
        li = self.of.getLogin(
            vol.getVolunteerFirstName(), 
            vol.getVolunteerLastName(), 
            self.sessionData.getOrganization())
        if not li: 
            org = self.sessionData.getOrganization()
            li = self.of.createLogin(strippedName, name, org,admLoginId)
            li.setLoginStatus(self.sessionData.resetStatus)
            li.save()
        vol.setLogin(li)
        vol.save()
        return vol    

    def validateDates(self, start=None, end=None, requireBoth=False): 
        msg = ""
        ok = True
        fmt = "%m/%d/%Y"
        if requireBoth: 
            if Utils.isBlank(start) or Utils.isBlank(end): 
                msg += "You must specify both start date and end date"
                ok = False            
        else: 
            if Utils.isNotBlank(start): 
                try:
                    DT.strptime(start, fmt).date()
                except: 
                    ok = False
                    msg += "Start Date is invalid<br/>"
            else:
                msg = 'Start Date was missing'
                ok = False
            if Utils.isNotBlank(end): 
                try:
                    DT.strptime(start, format).date()
                except: 
                    ok = False
                    msg += "End Date is invalid<br/>"            
            if Utils.isBlank(start) and Utils.isBlank(end): 
                ok = False
                msg += "Neither Start Date nor End Date is specified<br/>"
            if start and end:
                if start > end: 
                    ok = False
                    msg += "Start Date not before End Date<br/>"
        if not ok: 
            raise InvalidDateException(msg)
        return True
    

class BreadCrumb(SessionDataBean):
    
    def __init__(self, name, url):
        self.name = name
        self.url = url
        
    def getName(self):
        return self.name

    def getUrl(self):
        return self.url


class BreadCrumbManager(SessionDataBean):

    breadcrumbs = []

    @staticmethod
    def getBreadcrumbs():
        return BreadCrumbManager.breadcrumbs

    @staticmethod
    def getLastBreadcrumb():
        result = None
        if BreadCrumbManager.breadcrumbs:
            result = BreadCrumbManager.breadcrumbs[-1]
        return result
    
    @staticmethod
    def removeLastBreadcrumb():
        result = None
        if BreadCrumbManager.breadcrumbs:
            result = BreadCrumbManager.breadcrumbs.pop()
        return result

    @staticmethod
    def add(breadcrumb):
        if ("home" in breadcrumb.getName() and "/help/" not in breadcrumb.getUrl().lower())\
        or (breadcrumb.getName().endswith("login") and "/help/" not in breadcrumb.getUrl().lower()):
            BreadCrumbManager.breadcrumbs = []
        else:
            if "/help/" not in breadcrumb.getUrl().lower() and \
            'passwordchange' not in breadcrumb.getUrl().lower():
                found = False
                idx = 0
                for b in BreadCrumbManager.breadcrumbs:
                    if breadcrumb.getUrl() == b.getUrl():
                        found = True
                        break
                    idx += 1
                if found:
                    try:
                        BreadCrumbManager.breadcrumbs.pop(idx)
                    except:
                        pass
                else:
                    BreadCrumbManager.breadcrumbs.append(breadcrumb)
  

class DefaultBean(SessionDataBean):
    
    def __init__(self, request):
        super().__init__(request)
        self.page = ""
    

    def getPage(self):
        return self.page

    def setPage(self, page):
        self.page = page

    def getPageTitle(self):
        return "Volunteer Scheduler " + self.page
    
    def getHelp(self):
        return "<a href='" + str(self.getRequestServletPath())\
             + "/vs/help/" + self.getPageName() + ".html>Help</a>"
    
    def getPageName(self):
        result = ''
        uri = self.getRequest().getRequestURI()
        index = uri.rfind('/')  
        if index > 0:      
            result = uri[index + 1:]
            index = result.find(".")
            if index > 0:
                result = result[0, index]
        return result

    def addBreadCrumb(self):
        result = ''
        uri = self.getRequest().getRequestURI()
        qry = self.getRequest().getQueryString()
        if Utils.isNotBlank(qry):            
            uri += "?"
            uri += qry
        BreadCrumbManager.add(BreadCrumb(self.getPageName(), uri))
        first = True
        bcs = BreadCrumbManager.getBreadcrumbs()
        for b in bcs:
            if not first:
                result += '&nbsp|&nbsp'
            first = False
            result += "<a href='"
            result += b.getUrl()
            result += "'>"
            result += b.getName()
            result += "</a>"
        return result

    def isLoggedIn(self):
        result = False
        login = self.sessionData.currentLogin
        if login and login.isReady():
            result = True
        return result

    def getLogin(self):
        return self.sessionData.currentLogin

    def setLogin(self, login):
        self.sessionData.currentLogin = login

    def getAssignmentsLink(self):
        return self.getRequestServletPath() + Menu.ASSIGNMENTS

    def getOrganizationsLink(self):
        return self.getRequestServletPath() + Menu.ORGANIZATIONS

    def getEventsLink(self):
        return self.getRequestServletPath() + Menu.EVENTS

    def getLocationsLink(self):
        return self.getRequestServletPath() + Menu.LOCATIONS

    def getResourcesLink(self):
        return self.getRequestServletPath() + Menu.RESOURCES

    def getPasswordChangeLink(self):
        return self.getRequestServletPath() + Menu.PASSWORD_CHANGE

    def getSchedulesLink(self):
        return self.getRequestServletPath() + Menu.SCHEDULES\

    def getReportsLink(self):
        return self.getRequestServletPath() + Menu.REPORTS

    def getUtilitiesLink(self):
        return self.getRequestServletPath() + Menu.UTILITIES

    def getHomeLink(self):
        return self.getRequestServletPath() + Menu.HOME

    def getHouseholdsLink(self):
        return self.getRequestServletPath() + Menu.HOUSEHOLDS

    def getVolunteersLink(self):
        return self.getRequestServletPath() + Menu.VOLUNTEERS

    def getVolunteerHomeLink(self):
        return self.getRequestServletPath() + Menu.VOLUNTEER_HOME

    def getSkillsLink(self):
        return self.getRequestServletPath() + Menu.SKILLS

    def logout(self):
        self.sessionData.currentLogin = None
        return Login.LOGIN_MAIN
 
 
class AddressBean(DefaultBean):
    def __init__(self, request):
        super().__init__(request)

    def setupAddress(self, address):
        if isinstance(address, Address):
            address = address.myDb
        result = {}
        if address:
            result['address'] = address
            if address.street:
                result['street'] = address.street
            if address.addressLineTwo:
                result['addressLineTwo'] = address.addressLineTwo
            if address.city:
                result['city'] = address.city
            if address.state:
                result['state'] = address.state
            if address.postalCode:
                result['postalCode'] = address.postalCode
            if address.phone:
                result['phone'] = address.phone
            if address.mobilePhone:
                result['mobilePhone'] = address.mobilePhone
            if address.fax:
                result['fax'] = address.fax
            if address.pager:
                result['pager'] = address.pager
            if address.email:
                result['email'] = address.email
        return result

    def setAddressValues(self, request, address):
        if address and request:
            if isinstance(address, Address):
                address = address.myDb
            street = request.POST.get("street")
            addressLineTwo = request.POST.get("addressLineTwo")
            city = request.POST.get("city")
            state = request.POST.get("state")
            postalCode = request.POST.get("postalCode")
            phone = request.POST.get("phone")
            mobilePhone = request.POST.get("mobilePhone")
            fax = request.POST.get("fax")
            pager = request.POST.get("pager")
            email = request.POST.get("email")
            address.street = street
            address.addressLineTwo = addressLineTwo
            address.city = city
            address.state = state
            address.postalCode = postalCode
            address.phone = phone
            address.mobilePhone = mobilePhone
            address.fax = fax
            address.pager = pager
            address.email = email
            add=Address(address)
            add.save()#this should force attribute validatiobs & may throw an exception
    
class ActivityEditBean(DefaultBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def setup(self):
        result = {}
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = self.of.getOrgid(org)
        oid = request.GET.get('id')
        pid = request.GET.get('projectID')
        tid = request.GET.get('taskID')
        #print('LocationEditBean setup ' + str(oid))
        if not oid:
            oid = self.sessionData.oid
        else:
            self.sessionData.oid = oid 
        act = self.of.getActivity(oid=oid,dbo=True)
        #print('LocationEditBean setup ' + str(loc))
        result['oid'] = oid
        result['activity'] = act
        result['orgID'] = orgid
        result['projectID'] = pid
        result['taskID'] = tid
        result['date'] = self.getActivityDate(act)
        result['maxDate'] = self.getMaximumDate(act)
        result['minDate'] = self.getMinimumDate(act)
        result['teamSelect'] = self.getTeamSelect(act, org)
        result['volunteerSelect'] = self.getVolunteerSelect(act, org)
        return result
    
    def getMinimumDate(self, act):
        dat = act.date
        if not dat:
            dat = DT.now().date()
        dat = dat - relativedelta(years=2)
        return dat.strftime("%Y-%m-%d")
    
    def getMaximumDate(self, act):
        dat = act.date
        if not dat:
            dat = DT.now().date()
        dat = dat + relativedelta(years=2)
        return dat.strftime("%Y-%m-%d")
    
    def getActivityDate(self, act):
        dat = act.date
        if not dat:
            dat = DT.now().date()
        return dat.strftime("%Y-%m-%d")
    
    def getTeamSelect(self, activity, org):
        tmId = activity.team_id
        result = '\n<label for="teams">Team: </label>'
        result += '\n<select id="teams" name="team">'
        result += '\n<option value="">Select a Team</option>'
        for tm in self.of.getTeams(org, dbo=True):
            result += '\n<option value="'
            result += str(tm.teamID)
            result += '"'
            if tmId and tmId == tm.teamID:
                result += ' selected'
            result += '>'
            result += tm.teamName
            result += '</option>'
        result += '</select>'
        return result
        
    def getVolunteerSelect(self, activity, org):
        volId = activity.volunteer_id
        result = '\n<label for="volunteers">Volunteer: </label>'
        result += '\n<select id="volunteers" name="volunteer">'
        result += '\n<option value="">Select a Volunteer</option>'
        for vol in self.of.getVolunteers(org, dbo=True):
            result += '\n<option value="'
            result += str(vol.volunteerID)
            result += '"'
            if volId == vol.volunteerID:
                result += ' selected'
            result += '>'
            result += str(vol)
            result += '</option>'
        result += '</select>'
        return result
     
     
    def submit(self):
        request = self.sessionData.request
        oid = request.POST.get('oid')
        action = request.POST.get('action') 
        name = request.POST.get('name')  
        hoursWorked = request.POST.get('hoursWorked') 
        description = request.POST.get('description')
        actDate = request.POST.get('date')  
        teamID = request.POST.get('teamID')
        volunteerID = request.POST.get('volunteerID')    
        '''print('ActivityEditBean oid ' + str(oid) + ' action ' + str(action) \
              + ' name ' + str(name) + ' hoursWorked ' + str(hoursWorked)\
              + ' description "' + str(description) + '" date ' + str(actDate)\
              + ' teamID ' + str(teamID) + ' volunteerID ' + str(volunteerID))'''
        if oid:
            if name and len(name.strip()) > 1:
                if action:
                    act = self.of.getActivity(oid=oid, dbo=True)
                    if act:
                        if action == 'Save':
                            act.name = name
                            act.description = description
                            if hoursWorked:
                                hw = round(float(hoursWorked), 2)
                                act.hoursWorked = hw
                            else:
                                act.hoursWorked = 0
                            if actDate:
                                act.date =  DT.strptime(actDate, "%Y-%m-%d").date() 
                            if teamID:
                                act.team_id = int(teamID)
                            else:
                                act.team_id = None
                            if volunteerID:
                                act.volunteer_id = int(volunteerID)
                            else:
                                act.volunteer_id = None
                            with transaction.atomic():
                                act.save()
                        elif action == 'Delete':
                            #print('ActivityEditBean deleting')
                            with transaction.atomic():
                                act.deleteFlag=True
                                act.save()
                                #print('ActivityEditBean deleted')
                        else:
                            raise InvalidArgumentException('action')
                    else:
                        raise InvalidArgumentException('no activity with id ' + str(oid))
                else:
                    raise MissingParameterException('action not provided')     
            else:
                raise MissingArgumentException('name must not be blank or all spaces')
        else:
            raise MissingParameterException('oid not provided')     
 
     
    
class ConfigurablePropertiesBean(DefaultBean):

    def __init__(self, request):
        super().__init__(request)
    
    def setup(self):
        result = {}
        org = self.sessionData.getOrganization()
        
        result["cps"] = self.of.getConfigurableProperties(org, dbo=True)
        result['orgid'] = self.of.getOrgid(org)
        return result
    
    def submit(self, request):
        #for key, values in request.POST.lists():
        #   print(key, values)
        result = '/vs/configurableProperties'
        ids = request.POST.getlist('ids[]')
        vals = request.POST.getlist('vals[]')
        #print(ids)
        for index, oid in enumerate(ids):
            cp = self.of.getConfigurableProperty(oid=oid, dbo=True)
            if cp:
                val = vals[index]
                if cp.propertyValue != val:
                    cp.propertyValue = val
                    try:
                        cp.save()
                    except Exception as e:
                        super().handleException(e)
                        raise e  
        return result
    
class HelpBean(DefaultBean):
    HELP_FOOTER_VOLUNTEER_ENTRIES = [
        "<BR/>",
        "<table class=\"helpMenuTable\" width=\"100%\">",
        "    <thead class=\"helpMenuTable\">Click below for help on:</thead>",
        "    <tr>",
        "        <!--td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/volunteerOverview.html\" title=\"overview\">",
        "                Volunteer Scheduler overview</A>",
        "        </td-->",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/menuVolunteer.html\" title=\"Menu help\">",
        "                Menu</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/volunteerUpdateLimited.html\" title=\"Home Page help\">",
        "                Home Page</A>",
        "        </td>",
        "    </tr>",
        "</table>"
    ]

    HELP_FOOTER_ENTRIES = [
        "<BR/>",
        "<table class=\"helpMenuTable\" width=\"100%\">",
        "    <thead class=\"helpMenuTable\">Click below for help on:</thead>",
        "    <tr>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/overview.html\" title=\"Overview\">",
        "                Volunteer Scheduler overview</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/menu.html\" title=\"Menu help\">",
        "                Menu</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/home.html\" title=\"Home Page help\">",
        "                Home Page</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/organizations.html\" title=\"Organizationss List Page help\">",
        "               Organizations</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/projects.html\" title=\"Projects List Page help\">",
        "               Projects</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/schedules.html\" title=\"Schedules List Page help\">",
        "               Schedules</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/locations.html\" title=\"Locations List Page help\">",
        "               Locations</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/resources.html\" title=\"Resources List Page help\">Resources</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/events.html\" title=\"Events List Page help\">Events</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/households.html\" title=\"Households List Page help\">",
        "               Households</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/volunteerDetails.html\" title=\"Volunteer Edit Page help\">",
        "               Volunteers</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/skills.html\" title=\"Skills List Page help\">Skills</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/reports.html\" title=\"Reports Page help\">Reports</A>",
        "        </td>",
        "        <td class=\"helpMenuTable\">",
        "            <A class='inText' href=\"$$WEBAPP$$/volsched/help/utilities.html\" title=\"Utilities Page help\">",
        "               Utilities</A>",
        "        </td>",
        "    </tr>",
        "</table>"
    ]

    def __init__(self, arg):
        self.arg = arg
        print(arg)
        self.menuName = 'menu'
        
    def setup(self):
        pass
    
    def getWebapp(self):
        return self.getRequestServletPath()

    def getHelpHeader(self):
        if self.isVolunteer():
            self.menuName = "menuVolunteer"
        result = "\n<script>\n"
        result += "function loaded() {\n"
        result += "setHeader(\"Help\")\n"
        result += "}\n"
        result += "</script>"
        result += "From this page you can:\n"
        result += "<ol>\n"
        result += "<li><div class=\"helpItem\">Logout</div>Click on the hyperlink in the title bar.</li>\n"
        result += "<li><div class=\"helpItem\">Get help</div>Click on the hyperlink in the title bar.</li>\n"
        result += "<li><div class=\"helpItem\">Select one of the options from the <A  href=\""
        result += self.getRequestServletPath()
        result += ("/volsched/help/" + self.menuName + ".html\"")
        result += " title=\"Menu Page help\">Menu</A></div> on the left side of the page.</li>\n"
        result += "<li>If you have visited more than one page, you can return to sny "
        result += "of those pages by clicking on the appropriate hyperlink in the title bar.</li>\n"
        return result

    def getMenuHeader(self):
        if self.isVolunteer():
            self.menuName = "menuVolunteer"
        result = "\n<script>\n"
        result += "function loaded() {\n"
        result += "setHeader(\"Help\")\n"
        result += "}\n"
        result += "</script>"
        result += "From this page you can:\n"
        result += "<ol>\n"
        result += "<li><div class=\"helpItem\">Logout</div>Click on the hyperlink in the title bar.</li>\n"
        result += "<li><div class=\"helpItem\">Get help</div>Click on the hyperlink in the title bar.</li>\n"
        result += "<li>If you have visited more than one page, you can return to sny "
        result += "of those pages by clicking on the appropriate hyperlink in the title bar.</li>\n"
        return result

    def getHelpReturn(self):
        result = ""
        bc = BreadCrumbManager.getLastBreadcrumb()
        result += "Click <a href=\""
        if bc:
            result += bc.getUrl()
        else:
            result += (self.getRequestServletPath() + Menu.HOME)
        result += "\">here</a> to return to the Volunteer Scheduler.<br/>"
        return result

    def getHelpFooter(self):
        replacementString = self.getRequestServletPath()
        result = "</ol>"
        result += self.getHelpReturn()
        text = HelpBean.HELP_FOOTER_ENTRIES
        if self.isVolunteer():
            text = HelpBean.HELP_FOOTER_VOLUNTEER_ENTRIES
        for  s in text:
            s = s.replace('$$WEBAPP$$', replacementString)
            result += s
            result += "\n"
        return result


class HomeBean(DefaultBean):

    def __init__(self, request):
        super().__init__(request)
        self.volunteer = None
        self.setup()

    def getLogin(self):
        return self.sessionData.getCurrentLogin()
    
    def setup(self):
        result = {}
        #print('houseolds ' + str(self.getHouseholdsTable()))
        #print('volunteers ' + str(self.getVolunteersTable()))
        if not self.sessionData.organization and len(self.sessionData.orgs)==1:
            self.sessionData.organization = self.sessionData.orgs[0] # kluge
        if not self.sessionData.organization:
            raise NeedOrganizationException()
        result['households'] = self.getHouseholdsTable()
        result['volunteers'] = self.getVolunteersTable()
        #print(result['households'])
        #print(result['volunteers'])
        return result
    
    def isVolunteerUser(self):
        login = SessionData().currentLogin
        return SecurityUtils.isVolunteerUser(login)

    def getVolunteer(self):
        if not self.volunteer:
            try:
                self.volunteer = self.of.getVolunteer(self.getLogin())
            except Exception as e:
                super().handleException(e)         
        return self.volunteer
    
    def getHouseholds(self):
        #print('getHouseholds org ' + str(self.sessionData.organization))
        return self.of.getHouseholds(org=self.sessionData.organization,dbo=True)
    
    def getVolunteers(self):
        return self.of.getVolunteers(org=self.sessionData.organization,dbo=True)

    def getHouseholdsTable(self):
        return super().multiColumnTableRows("Households",
                8,
                125,
                self.getHouseholds(),
                "/vs/householdEdit" +  "?cameFromHome=True",
                style='class=listTable')
    
    def getVolunteersTable(self):
        return super().multiColumnTableRows("Volunteers",
                8,
                125,
                self.getVolunteers(),
                "/vs/volunteerEdit" + "?cameFromHome=true",
                style='class=listTable')
    

    def redirect(self):
        return "volunteerDetails?cameFromhome=true&id=" + self.getVolunteer().getID()    

    
class HouseholdEditBean(AddressBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def setup(self):
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = self.of.getOrgid(org)
        oid = request.GET.get('id')
        if not oid:
            oid = self.sessionData.oid
        else:
            self.sessionData.oid = oid 
        cameFromHouseholds = request.GET.get('cameFromHouseholds')
        if not cameFromHouseholds:
            cameFromHouseholds = request.POST.get('cameFromHouseholds')
        if cameFromHouseholds and cameFromHouseholds.lower() == 'true':
            pass
        else:
            cameFromHouseholds = 'false'
            
        cameFromHome = request.GET.get('cameFromHome')
        if not cameFromHome:
            cameFromHome = request.POST.get('cameFromHome')
        if cameFromHome and cameFromHome.lower() == 'true':
            pass
        else:
            cameFromHome = 'false'
            
        #print('HouseholdEditBean setup ' + str(oid))
        hh = self.of.getHousehold(oid=oid,dbo=True)
        #print('HouseholdEditBean setup ' + str(hh.address))
        address = None
        if hh:
            address = hh.address
            if not address and hh.address_id:
                address - self.of.getAddress(hh.address_id, dbo=True) 
        result = super().setupAddress(address)
        result['oid'] = oid
        result['household'] = hh
        result['firstName'] = hh.householdFirstName
        result['lastName'] = hh.householdLastName
        result['cameFromHome'] = cameFromHome
        result['orgID'] = orgid
        result['volunteers'] = self.getTable(hh,cameFromHome, cameFromHouseholds)
        return result
    
    def getTable(self, hh,cameFromHome, cameFromHouseholds):
        result = ''
        dArgs = '?cameFromHouseholds=' + str(cameFromHouseholds)
        dArgs += '&cameFromHome=' + str(cameFromHome)
        if hh and hh.volunteers.all():
            result = self.multiColumnTableRows("Volunteers",
                    size=5,
                    items=hh.volunteers.all(),
                    style='class=listTable',
                    dest="/vs/volunteerEdit" + dArgs) 
        return result
     
    def submit(self):
        request = self.sessionData.request
        oid = request.POST.get('id')  
        action = request.POST.get('action')
        #print('HouseholdEditBean oid ' + str(oid) + ' action ' + str(action) + ' name ' + str(name))
        if oid:
            if action:
                hh = self.of.getHousehold(oid=oid)
                if action == 'Save':
                    #print('HouseholdEditBean submit ' + str(request.POST))
                    fName = request.POST.get('first')
                    lName = request.POST.get('last')
                    hh.setHouseholdFirstName(fName)
                    hh.setHouseholdLastName(lName)
                    super().setAddressValues(request, hh.getAddress())
                    #print('HouseholdEditBean post: ' + str(request.POST))
                    with transaction.atomic():
                        hh.save()
                elif action == 'Delete':
                    with transaction.atomic():
                        hh.delete()
                else:
                    raise InvalidArgumentException('action must be Save or Delete')
            else:
                raise MissingParameterException('action not specified')
        else:
            raise MissingParameterException('oid not specified')     
       
    
class HouseholdsBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        result = {
            'err':False,
            'households' : self.getTable()
            }
        return result
        
    def submit(self, request):
        result = {'err': False}
        error = False
        errorMessage = ""
        first = request.POST.get('first')
        last = request.POST.get('last')
        if first is None or not first.strip():
            error = True
            errorMessage = 'First name missing'
        if last is None or not last.strip():
            error = True
            errorMessage += '\nLast name missing'
        if error:
            result['err'] = True
            result['errorMessage']=errorMessage    
        else:
            try:
                me = self.sessionData.getCurrentLogin()
                if isinstance(me,Login):
                    me = me.myDb
                uid = me.loginID
                org = self.sessionData.organization
                h = self.of.getNewHousehold(first, last, uid, org)
                self.of.getNewVolunteer(h, uid, org, first, last, dbo=True)
                login = "".join((first + last).split())
                name = first + ' ' + last
                self.of.getNewLogin(login,name,uid, 'Password1','secret', org,dbo=True)
            except Exception as e:
                super().handleException(e)
                result['err'] = True
                result['errorMessage']=str(e) 
        return result
    
    def getTable(self):
        #print(self.sessionData.orgs)
        org = self.sessionData.organization
        items = self.of.getHouseholds(org=org, dbo=True)
        return self.multiColumnTableRows("Households",
                size=5,
                items=items,
                style='class=listTable',
                dest="/vs/householdEdit?cameFromHome=False&cameFromHouseholds=true")    
  
    
class LocationEditBean(DefaultBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def setup(self):
        result = {}
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = org.organizationID
        if isinstance(org, Organization):
            orgid = orgid.value
        oid = request.GET.get('id')
        #print('LocationEditBean setup ' + str(oid))
        if not oid:
            oid = self.sessionData.oid
        else:
            self.sessionData.oid = oid 
        loc = self.of.getLocation(oid=oid,dbo=True)
        #print('LocationEditBean setup ' + str(loc))
        result['oid'] = oid
        result['name'] = loc.locationName
        result['orgID'] = orgid
        result['nameMaxLength'] = Location.NAME_LENGTH
        return result
     
    def submit(self):
        request = self.sessionData.request
        oid = request.POST.get('oid')  
        action = request.POST.get('action') 
        name = request.POST.get('name') 
        #print('LocationEditBean oid ' + str(oid) + ' action ' + str(action) + ' name ' + str(name))
        if oid:
            if name and len(name.strip()) > 1:
                if action:
                    loc = self.of.getLocation(oid=oid)
                    if action == 'Save':
                        loc.setLocationName(name)
                        with transaction.atomic():
                            loc.save()
                    elif action == 'Delete':
                        with transaction.atomic():
                            loc.delete()
                    else:
                        raise InvalidArgumentException('action')
            else:
                raise MissingArgumentException('name must not be blank or all spaces')
        else:
            raise MissingParameterException('oid not provided')     
 
        
class LocationsBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        result = {
            'err':False,
            'table' : self.getTable(),
            'nameMaxLength': Location.NAME_LENGTH
            }
        return result
        
    def submit(self):
        name = self.sessionData.request.POST.get('name')
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        result = {}
        error = False
        errorMessage = ""
        if Utils.isBlank(name):
            error = True
            errorMessage = "name not specified"
        else:
            loc = None
            try:
                loc = self.of.getLocation(name=name,org=org)
                if loc:
                    result = ""
                    error = True
                    errorMessage = "There is already a location named \"" + name + "\" in the database."
                else:
                    with transaction.atomic():
                        loc = self.of.getNewLocation(name, login.loginID, org)
                        loc.save()
            except Exception as pe:
                error = True
                errorMessage = str(pe)
        if error:
            result = self.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
            result['target']= Menu.LOCATIONS
        else:
            result = self.setup()
            result['err'] = False
            result['errMsg'] = errorMessage
            result['target']= Menu.LOCATIONS_BEAN
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    def getTable(self):
        org = self.sessionData.organization
        skills = self.of.getLocations(org=org,dbo=True)
        return self.multiColumnTableRows("Locations",
                size=5,
                items=skills,
                style='class=listTable',
                dest="/vs/locationEdit")
    
    
class LoginEditBean(DefaultBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def setup(self):
        result = {}
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = self.of.getOrgid(org)
        oid = request.GET.get('id')
        if not oid:
            oid = self.sessionData.oid
        else:
            self.sessionData.oid = oid 
        #print('LocationEditBean setup ' + str(oid))
        li = self.of.getLogin(oid=oid,dbo=True)
        result['oid'] = oid
        result['login'] = li.login
        result['name'] = li.loginName
        result['secret'] = Encrypter().decrypt(li.secret)
        result['password'] = li.loginName
        result['edit'] = True
        result['addOrUpdate'] = 'Update'
        result['password'] = self.getPassword(li)
        result['orgID'] = orgid
        result['statuses'] = self.getStatusOptions(li)
        result['securityGroups'] = self.getSecurityGroups(li, org)
        result['cancelReturn'] = '/vs/logins'               
        result['err'] = False
        return result 
    
    def getPassword(self, li):
        result = None
        pwd = self.of.getCurrentPassword(li,dbo=True)
        if pwd:
            result = Encrypter().decrypt(pwd.password)
        return result
    
    def getStatusOptions(self, li):
        result = ''
        if isinstance(li,Login):
            li = li.myDb
        liStatId = li.loginStatus_id
        for dbo in self.of.getLoginStatuses(dbo=True):
            result += '\n<option value="'
            result += str(dbo.loginStatusID)
            result += '"'
            if dbo.loginStatusID == liStatId:
                result += ' selected'
            result += '>'
            result += dbo.loginStatusDescription
            result += '</option>'
        return result
    
    def getSecurityGroups(self, li, org):
        if isinstance(li,Login):
            li = li.myDb
        sgs = self.of.getSecurityGroups(org=org,dbo=True)
        lisgs = self.of.getSecurityGroups(li=li,dbo=True)
        lids = {}
        for dbo in lisgs:
            lids[dbo.securityGroupID]='a'
        result = ''
        for dbo in sgs:
            result += '\n<option value="'
            result += str(dbo.securityGroupID)
            result += '"'
            if lids.get(dbo.securityGroupID):
                result += ' selected'
            result += '>'
            result += dbo.securityGroupName
            result += '</option>'
        return result
     
    def submit(self):
        request = self.sessionData.request
        myId = self.sessionData.getCurrentLogin().loginID
        oid = request.POST.get('loginID')  
        action = request.POST.get('action') 
        name = request.POST.get('name')
        loginParm = request.POST.get('login')
        password = request.POST.get('password')
        secret = request.POST.get('secret') 
        statusId = request.POST.get('status')
        securityGroupIds = request.POST.getlist('sgs[]') 
        print('LoginEditBean oid ' + str(oid) + ' action ' + str(action) \
              + ' name ' + str(name) + ' login ' + str(loginParm) \
              + ' password ' + str(password) + ' secret ' + str(secret)
              + ' statusId ' + str(statusId) + ' securityGroupIds ' + str(securityGroupIds))
        self.checkParameter(oid)
        self.checkParameter(action)
        self.checkParameter(name)
        self.checkParameter(loginParm)
        self.checkParameter(password)
        self.checkParameter(secret)
        self.checkParameter(statusId)
        li = self.of.getLogin(oid=oid)
        self.checkParameter(li, 'login object with id = ' + str(oid))
        if action == 'Delete':
            with transaction.atomic():
                li.myDb.loginUpdateUser = myId
                li.myDb.loginUpdateDate = DT.now()
                print('LoginEditBean deleting')
                li.delete()
                print('LoginEditBean deleted ' + str(li.deleteFlag.value))
        elif action == 'Save':    
            needed = False
            if loginParm != li.getLogin():
                li.setLogin(loginParm)
                needed = True
            if name != li.getLoginName():
                li.setLoginName(name)
                needed = True
            pwd = Encrypter().decrypt(li.getPassword().getPassword())
            if pwd != password:
                #print('"' + str(pwd) + '"')
                #print('"' + str(password) + '"')
                li.setPassword(password, myId)
                needed = True
            if Encrypter().encrypt(secret) != li.getSecret:
                li.setSecret(secret)
                needed = True
            if statusId != str(li.getLoginStatusID()):
                lis = self.of.getLoginStatus(int(statusId))
                li.setLoginStatus(lis)
                needed = True
            self.checkSecurityGroups(li, securityGroupIds)
            if needed:
                with transaction.atomic():
                    li.setLoginUpdateUser(myId)
                    li.setLoginUpdateDate(DT.now())
                    li.save()
        else:
            raise InvalidArgumentException('action')
        
    def checkSecurityGroups(self, li, ids):
        removed = []
        added = []
        result = False
        lisgs = self.of.getSecurityGroups(li=li, dbo=True) 
        #print('ids ' + str(ids))
        #print('lisgs ' + str(lisgs))
        if not ids:
            print('removing all')
            li.myDb.securityGroups.clear()
            li.clearSecurityGroups()
        else:
            for i in ids:
                found = False
                for sg in lisgs:
                    if sg.securityGroupID == int(i):
                        found = True
                        break
                if found:
                    print('found ' + str(sg))
                    continue
                added.append(i)
            for sg in lisgs:
                found = False
                for i in ids:
                    if int(i) == sg.securityGroupID:
                        found = True
                        break
                if found:
                    continue
                removed.append(sg)
            for i in added:
                sg = self.of.getSecurityGroup(oid=int(i),dbo=True)
                li.securityGroups.append(sg)
                li.myDb.securityGroups.add(sg)
                print('added ' + str(sg))
            for sg in removed:
                print('removed ' + str(sg))
                try:
                    li.securityGroups.remove(sg)
                except:
                    pass
                li.myDb.securityGroups.remove(sg)
        if added or removed:
            result = True
        return result
        
    def checkParameter(self, parm, msg=None):
        if not parm:
            if msg:
                raise MissingParameterException(msg)
            else:
                raise MissingParameterException(Utils.name_of_object(parm))
   
class LoginBean(DefaultBean):
    LOGIN_CANCEL = ''
    LOGIN_FAILED = 'vs/login.html'
    LOGIN_GET_ORG = "vs/selectOrg,html"
    LOGIN_HELP = "vs/help/login.html"
    LOGIN_MAIN = "vs/login.html"
    LOGIN_RESET_HELP = "vs/help/resetLogin.html"
    LOGIN_PWD_CHANGE_HELP = "/vs/help/passwordChange.html"
    LOGIN_RESET = "vs/resetLogin.html"
    
    def __init__(self, request):
        super().__init__(request)
        self.name = None
        self.password = None
        self.secret = None
        self.error = False
        self.errorMessage = None
        
    def setup(self):
        pass

    def getLoginID(self):
        return self.sessionData.loginID
    
    def setLoginID(self, loginID):
        self.sessionData.loginID = loginID
    
    def getOrganizationId(self):
        return self.sessionData.organizationId

    def getSecret(self):
        return self.secret
    
    def setSecret(self, secret):
        self.secret = secret
    
    def getName(self):
        return self.name
    
    def setName(self, name):
        self.name = name
    
    def getPassword(self):
        return self.password
    
    def getResetLogin(self):
        return LoginBean.LOGIN_RESET
    
    def setPassword(self, password):
        self.password = password
    
    def getMaxNameLength(self):
        return Login.LOGIN_NAME_MAX_SIZE
    
    def getMaxPasswordLength(self):
        return Login.PASSWORD_MAX_ENCRYPTED_SIZE
    
    def getMaxSecretLength(self):
        return Login.SECRET_MAX_ENCRYPTED_SIZE
    
    def getOrgs(self):
        result = self.sessionData.getOrgs()
        if result.size() > 1:
            Collections.sort(result, OrganizationComparator())
        return result
    
    def invalidTries(self):
        return str(Login.getMaxFailedLogins())
    
    def loginPage(self):
        return LoginBean.LOGIN_MAIN
    
    def loginSelectOrgPage(self):
        return LoginBean.LOGIN_GET_ORG 
    
    def passwordChangeHelp(self):
        return LoginBean.LOGIN_PWD_CHANGE_HELP
    
    def resetLoginHelp(self):
        return LoginBean.LOGIN_RESET_HELP
    
    def loginHelp(self):
        return LoginBean.LOGIN_HELP
    
    def cancel(self):
        self.error = False
        self.errorMessage = ""
        return LoginBean.LOGIN_CANCEL
    
    def reset(self):
        result = ""
        errs = self._validateReset()
        if len(errs) > 0:
            self.error = True
            self.errorMessage += self.validateErr(errs)
        else:
            try:
                li = self.of.getLogin(self.sessionData.loginID, self.sessionData.getOrganization())
                li.reset()
                li.save()
                result = LoginBean.LOGIN_CANCEL
            except Exception as e:
                super().handleException(e)
        return result
    
    def _validateReset(self):
        err = False
        result = []
        if Utils.isBlank(self.sessionData.loginID):
            err = True
            result.append("Login ID is blank")
        
        if Utils.isBlank(self.secret):
            err = True
            result.append("Secret Text is blank")
        
        if not err:
            try:
                li = self.of.getLogin(self.loginID, self.sessionData.getOrganization())
                if not li:
                    err = True
                    result.append("No such login")
                else:
                    encodedSecret = Encrypter().encrypt(self.secret)
                    if not encodedSecret == li.getSecret():
                        err = True
                        result.append("Secret is invalid")
            except Exception as e:
                self.handleException(e)
                self.errs.append(e.getMsg())
        return result
    
    def selectOrganization(self):
        try:
            org = self.of.getOrganization(self.getOrganizationId())
            if org:
                self.sessionData.setOrganization(org)
        except Exception as e:
            self.handleException(e)
        if org:
            return org
        else:
            return None 

    def attempt(self, li, password):
        error = False
        result = None
        org = self.sessionData.getOrganization()
        #print(self.sessionData.orgs)
        #print(org)
        if not org:
            self.tryForMatch(li, password)
            result = Menu.SELECT_ORG
        else:
            login = None
            try:
                login = self.of.getLogin(login=li, org=org)
                #print(login.getPassword())
            except NoLoginFoundException:
                    pass
            except Exception as e:
                self.handleException(e)
            if not login:
                result = None
                error = True
                self.sessionData.errorMessage = "No such login \"" + li + "\""
            else:
                self.sessionData.setCurrentLogin(login)
                if login.isLocked():
                    self.sessionData.setCurrentLogin(None)
                    result = None
                    error = True
                    self.sessionData.errorMessage = "Account is locked. Contact the administrator."
                elif not login.isAdmin() and login.isExpired():
                    result = Login.PASSWORD_EXPIRED
                elif login.isReset():
                    result = Login.LOGIN_STATUS_RESET
                else:
                    try:
                        #print('attempting ' + str(login.getPassword()))
                        login.attempt(password)
                        #print('attempt successful')
                    except AccountLockedException as e:
                        result = None
                        error = True
                        self.sessionData.errorMessage = "account is locked"
                    except AccountExpiredException as e:
                        result = None
                        error = True
                        self.sessionData.errorMessage = "account is expired"
                    except InvalidPasswordException as e:
                        result = None
                        error = True
                        self.sessionData.errorMessage = "wrong password"
                    if not error:
                        self.sessionData.errorMessage = None
                        self.sessionData.setCurrentLogin(login)
                        self.sessionData.currentLogin = login
                        #print('loginBean.attempt ' + str(self.sessionData.organization))
                        #print(self.sessionData)
                        #print(SessionData())
                        self.sessionData.currentLoginPrivileges = self.of.getCurrentUsersPrivileges(login)
                        result = Menu.HOME_BEAN
                    else:
                        result = Menu.LOGIN                        
        return result
    
    def tryForMatch(self, loginName, password):
        li = None
        enc = Encrypter()
        for dbo in DbLogin.objects.exclude(deleteFlag=True).filter(login=loginName):
            for pw in dbo.passwords.all().exclude(deleteFlag=True).order_by('-pk'):
                pwd = pw.password
                if pwd:
                    dpw = enc.decrypt(pwd)
                    #print(dpw)
                    if password == dpw:
                        li = dbo
                        break
            if li:
                break
        if li:
            self.sessionData.currentLogin = li

    def getOrgname(self, val):
        result = None
        org  = None
        orgs = {}
        try:
            lis = self.of.getLogins()
            for li in lis:
                org = li.getOrganization()
                if not org:
                    lid = li.getLoginOrganizationID()
                    if lid:
                        org = self.of.getOrganization(lid)
                if org:
                    orgs[org.getOrganizationName] = org
            if len(orgs) == 1:
                result = next(iter(org))
        except Exception as e:
            self.handleException(e)
        return result

        
class LoginsBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        org = self.sessionData.getOrganization()
        orgid = self.of.getOrgid(org)
        result = {
            'err': False,
            'table' : self.getTable(),
            'loginMaxLength': Login.LOGIN_MAX_SIZE,
            'nameMaxLength': Login.LOGIN_NAME_MAX_SIZE,
            'secretMaxLength': Login.SECRET_MAX_SIZE,
            'securityGroups': self.getSecurityGroupOptions(org)
            }
        result['edit'] = False
        result['addOrUpdate'] = 'Add'
        result['orgID'] = orgid
        result['cancelReturn'] = '/vs/utilities'  
        return result
    
    def getSecurityGroupOptions(self, org):
        sgs = self.of.getSecurityGroups(org, dbo=True)
        result = ''
        first = True
        for sg in sgs:
            if not first:
                result += '\n'
            first = False
            result += '<option value="'
            result += str(sg.securityGroupID)
            result += '"'
            if sg.securityGroupName.lower() == 'volunteers':
                result += ' selected '
            result += '>'
            result += str(sg.securityGroupName)
            result += '</option>'
        return result
        
    def submit(self):
        #for key, value in self.sessionData.request.POST.items():
        #    print(f"{key}: {value}")
        name = self.sessionData.request.POST.get('name', '')
        login = self.sessionData.request.POST.get('login','')
        secret = self.sessionData.request.POST.get('secret', '')
        securityGroups = self.sessionData.request.POST.getlist('sgs[]')
        print(securityGroups)
        if not self.sessionData.context:
            self.sessionData.context = {}
        clog = self.sessionData.getCurrentLogin()
        if isinstance(clog, DbLogin):
            lid = clog.loginID
        else:
            lid = clog.getLoginID()
        org = self.sessionData.organization
        result = {}
        error = False
        errorMessage = ""
        if Utils.isBlank(login):
            error = True
            errorMessage += "login not specified "
        if Utils.isBlank(name):
            error = True
            errorMessage += "name not specified "
        if Utils.isBlank(secret):
            error = True
            errorMessage += "secret not specified"
        #print(errorMessage)
        if not error:
            try:
                log = self.of.getLogin(login=login,org=org)
                if not log:
                    log = self.of.getDeletedLogin(login=login,org=org)
                if log:
                    result = ""
                    error = True
                    print('loginBean submit dup entry')
                    errorMessage = "There is already a login named \"" + name + "\" in the database."
                else:
                    with transaction.atomic():
                        #print('beginning txn')
                        li = self.of.getNewLogin(login, name, lid, 'Password1', secret, org, dbo=True)
                        for sgid in securityGroups:
                            sg = self.of.getSecurityGroup(oid=sgid, dbo=True)
                            li.securityGroups.add(sg)
            except InvalidAttributeValueException as e:
                msgs = e.getAllMsgs()
                errorMessage = ""
                for m in msgs:
                    errorMessage += m.getText()
                    errorMessage += "\n"
                error = True
            except Exception as e:
                error = True
                errorMessage = str(e)
                #super().handleException(e)
        if error:
            result = self.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
            result['target']= Menu.LOGINS_BEAN
        else:
            result = self.setup()
            result['err'] = False
            result['errMsg'] = errorMessage
            result['target']= Menu.LOGINS_BEAN
            self.sessionData.context = result
        return result
                
    def getTable(self):
        org = self.sessionData.organization
        logins = self.of.getLogins(org=org,dbo=True)
        return self.multiColumnTableRows("Logins",
                size=5,
                items=logins,
                style='class=listTable',
                dest="/vs/loginEdit")
    
       
    
class OrganizationEditBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self,oid=None):
        request = self.sessionData.request
        if not oid:
            oid = request.GET.get("id")
        if not oid:
            raise MissingParameterException('id')
        org = ObjectFactory().getOrganization(oid=oid,dbo=True)
        result = {
            'oid': oid,
            'org' : org,
            'organizationNameMaxLength': Organization.NAME_LENGTH
            }
        return result
    
    
class OrganizationsBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        result = {
            'err':False,
            'table' : self.getTable(),
            'organizationNameMaxLength': Organization.NAME_LENGTH
            }
        return result
        
    def submit(self):
        name = self.sessionData.request.POST.get('name')
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        result = {}
        error = False
        errorMessage = ""
        if Utils.isBlank(name):
            error = True
            errorMessage = "name not specified"
        else:
            org = None
            try:
                org = self.of.getOrganization(name=name)
                if org:
                    result = ""
                    error = True
                    errorMessage = "There is already an organization named \"" + name + "\" in the database."
                else:
                    with transaction.atomic():
                        OrganizationBuilder().build(name, self.sessionData.getCurrentLogin())
                        self.sessionData.orgs = self.of.getOrganizations(dbo=True,system=False)
            except Exception as pe:
                error = True
                errorMessage = str(pe)
        if error:
            result = self.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
            result['target']= Menu.ORGANIZATIONS
        else:
            result = self.setup()
            result['err'] = False
            result['errMsg'] = errorMessage
            result['target']= Menu.ORGANIZATIONS_BEAN
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        #print('OrganizationsBean.submit: ' + str(result)) 
        #print('OrganizationsBean.submit: ' + str(self.sessionData.currentLogin)) 
        return result
    
    def getTable(self):
        #print(self.sessionData.orgs)
        return self.multiColumnTableRows("Organizations",
                size=5,
                items=self.sessionData.orgs,
                style='class=listTable',
                dest="/vs/organizationEdit")
    
   
class OrganizationSelectionBean(DefaultBean):
    
    def __init__(self,request):
        try:
            super().__init__(request)
        except NeedOrganizationException:
            pass
        
    def setup(self):
        if not self.sessionData.currentLogin:
            dbo = DbLogin.objects.exclude(deleteFlag=True).filter(login='Admin').first()
            if dbo:
                self.sessionData.currentLogin = Login(dbo)
        result = {
            'table' : self.getTable()
            }
        return result
        
    def submit(self):
        error = False
        errorMessage = None
        name = self.sessionData.request.POST.get('name')
        #dict = self.sessionData.request.GET.dict()
        #for obj in list(dict):
        #    print(obj)
        #print('name ' + str(name))
        if Utils.isBlank(name):
            error = True
            errorMessage = "name not specified"
        else:
            org = None
            try:
                org = self.of.getOrganization(name=name)
                #print('OrganizationSelectionBean submit name=' + str(name) + ' ' + str(org))
                if org:
                    self.sessionData.organization = org
                    self.sessionData.init0()
                    result = "vs/login.html"
                else:
                    error = True
                    errorMessage = "No organization with name " + str(name)
            except Exception as pe:
                super().handleException(pe)
        context = self.setup()
        if error:
            context['errorMessage'] = errorMessage
        self.sessionData.context = context
        result = ''
        #print(self.sessionData.org) 
        return result
    
    def getTable(self):
        result = '<div class="listItem">'
        result += '\n<select id="organizationSelect" name="name"'
        result += ' class="centered">'
        for org in self.getOrganizations():
            result += '\n<option value="'
            result += str(org.organizationName)
            result += '">'
            result += str(org.organizationName)
            result += '</option>'
        result += '</select></div>'
        return result
    
    def getOrganizations(self):
        result = []
        for dbo in DbOrganization.objects.exclude(deleteFlag=True)\
        .exclude(organizationName='System')\
        .order_by('organizationName'):
            result.append(dbo)
        return result
  
    
class OrganizationUpdateBean(DefaultBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def submit(self):
        request = self.sessionData.request
        oid = request.POST.get('oid')  
        action = request.POST.get('action') 
        name = request.POST.get('name') 
        #print('OrganizationUpdateBean oid ' + str(oid) + ' action ' + str(action) + ' name ' + str(name))
        if oid:
            if action:
                org = ObjectFactory().getOrganization(oid=oid)
                if action == 'Save':
                    with transaction.atomic():
                        org.setOrganizationName(name)
                        org.save()
                elif action == 'Delete':
                    with transaction.atomic():
                        org.delete()
                else:
                    raise InvalidArgumentException('action')
                self.sessionData.orgs = []
                self.sessionData.init1()
        else:
            raise MissingParameterException('oid not provided')
        
class PrivilegesBean(DefaultBean):

    def __init__(self, request):
        super().__init__(request)
    
    def setup(self):
        result = {}
        #org = self.sessionData.getOrganization()
        result["table"] = self.getTable()
        return result
    
    def getTable(self):
        privs = self.of.getPrivileges(dbo=True)
        #print('PrivilegesBean getTable ' + str(privs))
        return super().multiColumnTableRows2("Privileges",
                5,
                400,
                privs,
                style='class="autoscroll400" ')
        
class ProjectEditBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self,oid=None):
        request = self.sessionData.request
        org = self.sessionData.organization
        cameFromProjectEdit = request.GET.get('cameFromProjectEdit')
        oid = request.GET.get("id")
        if not oid:
            oid = self.sessionData.projectID
        if not oid:
            raise MissingParameterException('id')
        self.sessionData.projectID=oid
        #print('ProjectEditBean setup ' + str(oid))
        project = self.of.getProject(oid=oid,dbo=True)
        result = {
            'projectID': oid,
            'project' : project,
            'nameMaxLength': Project.NAME_LENGTH,
            'statusSelect': self.getStatusSelect(project),
            'subprojects': self.getSubprojectsTable(project),
            'availableTeams': self.getAvailableTeamsTable(project, org),
            'assignedTeams': self.getAssignedTeamsTable(project, org),
            'ResourceCosts': self.getResourceCostsTable(project, org)
            }
        if project.parent_id:
            result['parentID'] = project.parent_id
            self.sessionData.projectNavigator.append(project.parent_id)
        else:
            result['parentID'] = None
        if cameFromProjectEdit is not None and cameFromProjectEdit.lower() == 'true':
            result['cameFromProjectEdit'] = True
            self.sessionData.cameFromProjectEdit = True
        else:
            self.sessionData.cameFromProjectEdit = None
        if project.projectStartDate:
            result['startDate'] = project.projectStartDate.strftime('%m/%d/%Y')
        if project.projectFinishDate:
            result['finishDate'] = project.projectFinishDate.strftime('%m/%d/%Y')
        return result
    
    def getResourceCostsTable(self,project, org):
        s = ''
        costs = {}
        #print('getResourceCostsTable')
        for tsk in self.of.getTasks(proj=project,dbo=True):
            #print(tsk)
            for res in tsk.resources.all():
                #print(res)
                usg = [0,0.00]
                count = 0
                for pru in DbProjectResourceUsage.objects.filter(task_id=tsk.taskID)\
                .filter(resource_id=res.resourceID):
                    count += pru.count
                    if count:
                        usg = costs.get(res.name)
                        if usg:
                            newUsg = [count + usg[0], (count * res.cost) + usg[1]] 
                            costs[res.name] = newUsg
                        else:
                            costs[res.name] = [count, count * res.cost]
        #print(costs)
        if costs:
            costs = dict(sorted(costs.items()))
            s = '\n<div class="table-container">'
            s += '\n<table  class="scrollableFixedHeader" border=1>'
            s += '\n<thead class="scrollableFixedHeader">'
            s += '\n<tr class="header-row-1"><th colspan=3>Resource Usage</th></tr>'
            s += '\n<tr class="header-row-2"><th>Item</th><th>Count</th><th>Cost</th></tr>'
            s += '</thead>\n<tbody>'
            for name in costs:
                usg = costs[name]
                #print(usg)
                s += '\n<tr><td>'
                s += name
                s += '</td><td>'
                s += str(usg[0])
                s += '</td><td>'
                s += str(usg[1])
                s +='</td></tr>'
            s += '\n</tbody>\n</table>\n</div>'
            return s
    
    def getAssignedTeamsTable(self,project, org):
        result = ""
        items = list(project.teams.all())
        if items:
            result = self.multiColumnTableRows2("Assigned Teams",
                size=5,
                items=items,
                style='class=autoscroll120',
                dest=("/vs/unassignTeam?projectID="\
                      + str(self.sessionData.projectID)))
        return result
    
    def getAvailableTeamsTable(self,project, org):
        result = ''
        assigned = {}
        for tm in project.teams.all():
            assigned[str(tm.teamID)] = tm
        items = []
        for tm in self.of.getTeams(org=org,dbo=True):
            if assigned.get(str(tm.teamID)):
                continue
            items.append(tm)
        if items:
            result = self.multiColumnTableRows2("Available Teams",
                size=5,
                items=items,
                style='class=autoscroll120',
                dest=("/vs/assignTeam?projectID="\
                      + str(self.sessionData.projectID)))
        return result
            
    def getSubprojectsTable(self, project):
        result = ''
        l = list(project.subprojects.all())
        items = []
        for p in l:
            if p.deleteFlag == True:
                continue
            items.append(p)
        #print('ProjectEditBean getSubprojectsTable ' + str(items))
        if items:
            result = self.multiColumnTableRows2("Subprojects",
                size=5,
                items=items,
                style='class=autoscroll120',
                dest=("/vs/projectEdit?cameFromProjectEdit=True&parent=" + str(project.projectID)))
        return result
            
    def getStatusSelect(self, project):
        result = '\n<label for="status">Status: </label>'
        result += '\n<select name="status" id="status">'
        result += '\n<option value="-1"> </option>'
        for ps in self.of.getProjectStatuses():
            result += '\n    <option value="'
            result += str(ps.getProjectStatusID())
            result += '"'
            if project and ps.getProjectStatusID() == project.projectStatus_id:
                result += ' selected'
            result += '>'
            result += ps.getProjectStatusDescription()
            result += '</option>'
        result += '\n</select>'
        return result
        
    def submit(self):
        oid = self.sessionData.request.POST.get('oid')
        name = self.sessionData.request.POST.get('name')
        start = self.sessionData.request.POST.get('startDate') 
        end = self.sessionData.request.POST.get('finishDate') 
        action = self.sessionData.request.POST.get('action') 
        status = self.sessionData.request.POST.get('status') 
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        result = {}
        error = False
        errorMessage = ""
        startDate = None
        endDate = None
        proj = self.of.getProject(oid=oid)
        if not proj:
            raise InvalidArgumentException('no project with id=' + str(oid))
        #print('ProjectEditBean submit ' + str(action) + ' oid= ' + str(oid))
        if action == 'Delete':
            print('ProjectEditBean submit delete ' + str(proj))
            try:
                with transaction.atomic():
                    proj.delete()
                #print('ProjectEditBean submit deleted ' + str(proj) + ' flag= ' + str(proj.deleteFlag.value))
            except Exception as e:
                super().handleException(e)
                error = True
                errorMessage = str(e)
        else:
            #print('ProjectEditBean submit ' + str(name))
            if Utils.isBlank(name):
                error = True
                errorMessage = "name not specified"
            if start:
                try:
                    startDate = date.strptime(start, '%m/%d/%Y')
                except ValueError:
                    error = True
                    errorMessage = 'start date must be mm/dd/yyyy'
            #print('ProjectEditBean submit ' + str(end))
            if end:
                try:
                    endDate = date.strptime(end, '%m/%d/%Y')
                except ValueError:
                    error = True
                    errorMessage = 'finish date must be mm/dd/yyyy'
            if not error:
                if startDate and endDate and (endDate < startDate):
                    error = True
                    errorMessage = 'start date must be before end date'
            if not error:
                #print('projectEditBean submit')
                proj2 = None
                proj2 = self.of.getProject(name=name,org=org)
                if proj2 and (proj2.getProjectStatusID() != proj2.getProjectStatusID()):
                    result = ""
                    error = True
                    errorMessage = "There is already a project named \"" + name + "\" in the database."
                else:
                    #print('projectEditBean submit' + str(status))
                    proj.setProjectName(name)
                    proj.setProjectStartDate(startDate)
                    proj.setProjectFinishDate(endDate)
                    proj.status = None
                    proj.projectStatus_id = status
                    try:
                        with transaction.atomic():
                            proj.save()
                    except Exception as pe:
                        super().handleException(pe)
                        error = True
                        errorMessage = str(pe)
        if error:
            result = self.setup(oid)
            result['err'] = True
            result['name'] = name
            result['startDate'] = start
            result['finishDate'] = end
            result['errMsg'] = errorMessage
        else:
            #print('ProjectEditBean submit calling setup after success ' + str(proj.deleteFlag) + ' oid ' + str(oid))
            result = self.setup(oid)
            #print('ProjectEditBean submit exiting up after success ' + str(proj.deleteFlag))
            result['err'] = False
            if self.sessionData.projectNavigator:
                result['parentID']=self.sessionData.projectNavigator.pop()
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        #print('ProjectEditBean submit exiting up after success ' + str(proj.deleteFlag))
        return result
                   
          
class ProjectsBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        result = {
            'err':False,
            'projectsTable' : self.getProjectsTable(),
            'teamsTable' : self.getTeamsTable(),
            'projectResourcesTable' : self.getProjectResourcesTable(),
            'nameMaxLength': Project.NAME_LENGTH
            }
        return result
        
    def submit(self):
        name = self.sessionData.request.POST.get('name')
        start = self.sessionData.request.POST.get('startDate') 
        end = self.sessionData.request.POST.get('finishDate') 
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        result = {}
        error = False
        errorMessage = ""
        startDate = None
        endDate = None
        #print('ProjectsBean submit ' + str(name))
        if Utils.isBlank(name):
            error = True
            errorMessage += "name not specified"
        if start:
            try:
                startDate = date.strptime(start, '%m/%d/%Y')
            except ValueError:
                error = True
                errorMessage += ' start date must be mm/dd/yyyy'
        if end:
            try:
                endDate = date.strptime(end, '%m/%d/%Y')
            except ValueError:
                error = True
                errorMessage += ' finish date must be mm/dd/yyyy'
        if not error:
            if startDate and endDate and (endDate < startDate):
                error = True
                errorMessage = 'start date must be before end date'
        if not error:
            proj = None
            try:
                proj = self.of.getProject(name=name,org=org)
                if proj:
                    result = ""
                    error = True
                    errorMessage = "There is already a project named \"" + name + "\" in the database."
                else:
                    lid = login.loginID
                    if isinstance(lid,Attribute):
                        lid = lid.value
                    proj = self.of.getNewProject(name, lid, org)
                    proj.setProjectStartDate(startDate)
                    proj.setProjectFinishDate(endDate)
                    with transaction.atomic():
                        proj.save()
            except Exception as pe:
                error = True
                errorMessage = str(pe)
        if error:
            result = self.setup()
            result['err'] = True
            result['name'] = name
            result['startDate'] = start
            result['finishDate'] = end
            result['errMsg'] = errorMessage
            result['target']= Menu.PROJECTS
        else:
            result = self.setup()
            result['err'] = False
            result['target']= Menu.PROJECTS_BEAN
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    def getProjectsTable(self):
        org = self.sessionData.organization
        items = self.of.getProjects(org=org,dbo=True,children=False)
        return self.multiColumnTableRows2("Projects",
                size=5,
                items=items,
                style='class=autoscroll120',
                dest="/vs/projectEdit")
    
    def getTeamsTable(self):
        org = self.sessionData.organization
        items = self.of.getTeams(org=org,dbo=True)
        return self.multiColumnTableRows2("Teams",
                size=5,
                items=items,
                style='class=autoscroll120',
                dest="/vs/teamEdit")
    
    def getProjectResourcesTable(self):
        org = self.sessionData.organization
        items = self.of.getProjectResources(org=org,dbo=True)
        return self.multiColumnTableRows2("Resources",
                size=5,
                items=items,
                style='class=autoscroll120',
                dest="/vs/projectResourceEdit")
    
    
class ProjectResourcesBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def submit(self):
        name = self.sessionData.request.POST.get('projectResourceName')
        count = self.sessionData.request.POST.get('count')
        cost = self.sessionData.request.POST.get('cost')
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        result = {}
        error = False
        errorMessage = ""
        if Utils.isBlank(name):
            error = True
            errorMessage = "Project Resource name not specified"
        else:
            projectsBean = ProjectsBean(self.sessionData.request)
            team = None
            try:
                pr = self.of.getProjectResource(name=name,org=org)
                if pr:
                    result = ""
                    error = True
                    errorMessage = "There is already a project resource named \"" + name + "\" in the database."
                else:
                    with transaction.atomic():
                        pr = self.of.getNewProjectResource(name, login.loginID, org)
                        if count:
                            pr.setCount(count)
                        if cost:
                            pr.setCost(cost)
                        pr.save()
            except Exception as pe:
                super().handleException(pe)
                error = True
                errorMessage = str(pe)
        if error:
            result = projectsBean.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
        else:
            result = projectsBean.setup()
            result['err'] = False
            result['errMsg'] = errorMessage
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    def getTable(self):
        org = self.sessionData.organization
        skills = self.of.getSkills(org,dbo=True)
        return self.multiColumnTableRows("Skills",
                size=5,
                items=skills,
                style='class=listTable',
                dest="/vs/skillEdit")

    
class ProjectResourceEditBean(DefaultBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def setup(self):
        result = {}
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = self.of.getOrgid(org)
        oid = request.GET.get('id')
        #print('LocationEditBean setup ' + str(oid))
        if not oid:
            oid = self.sessionData.oid
        else:
            self.sessionData.oid = oid 
        res = self.of.getProjectResource(oid=oid,dbo=True)
        #print('LocationEditBean setup ' + str(loc))
        result['oid'] = oid
        result['name'] = res.name
        result['amount'] = res.count
        result['cost'] = res.cost
        result['orgID'] = orgid
        result['nameMaxLength'] = Resource.NAME_MAXIMUM_LENGTH
        return result
     
    def submit(self):
        request = self.sessionData.request
        oid = request.POST.get('oid')  
        action = request.POST.get('action') 
        name = request.POST.get('name') 
        amount = request.POST.get('amount') 
        cost = request.POST.get('cost') 
        #print('LocationEditBean oid ' + str(oid) + ' action ' + str(action) + ' name ' + str(name))
        if oid:
            if name and len(name.strip()) > 1 and amount and Utils.isNumeric(amount,False):
                if action:
                    res = self.of.getProjectResource(oid=oid)
                    if res:
                        if action == 'Save':
                            res.setName(name)
                            res.setCount(amount)
                            res.setCost(cost)
                            with transaction.atomic():  
                                res.save()
                        elif action == 'Delete':
                            with transaction.atomic():
                                res.delete()
                        else:
                            raise InvalidArgumentException('action')
                    else:
                        raise InvalidArgumentException('no resource found in database')
            else:
                raise MissingArgumentException('name must not be blank or all spaces')
        else:
            raise MissingParameterException('oid not provided')     
            
    
class ResourceEditBean(DefaultBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def setup(self):
        result = {}
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = self.of.getOrgid(org)
        oid = request.GET.get('id')
        #print('LocationEditBean setup ' + str(oid))
        if not oid:
            oid = self.sessionData.oid
        else:
            self.sessionData.oid = oid 
            self.sessionData.projectID = oid
        res = self.of.getResource(oid=oid,dbo=True)
        #print('LocationEditBean setup ' + str(loc))
        result['oid'] = oid
        result['name'] = res.name
        result['amount'] = res.count
        result['orgID'] = orgid
        result['nameMaxLength'] = Resource.NAME_MAXIMUM_LENGTH
        return result
     
    def submit(self):
        request = self.sessionData.request
        oid = request.POST.get('oid')  
        action = request.POST.get('action') 
        name = request.POST.get('name') 
        amount = request.POST.get('amount') 
        #print('LocationEditBean oid ' + str(oid) + ' action ' + str(action) + ' name ' + str(name))
        if oid:
            if name and len(name.strip()) > 1 and amount and Utils.isNumeric(amount,False):
                if action:
                    res = self.of.getResource(oid=oid)
                    if res:
                        if action == 'Save':
                            res.setName(name)
                            res.setCount(amount)
                            with transaction.atomic():
                                res.save()
                        elif action == 'Delete':
                            with transaction.atomic():
                                res.delete()
                        else:
                            raise InvalidArgumentException('action')
                    else:
                        raise InvalidArgumentException('no resource found in database')
            else:
                raise MissingArgumentException('name must not be blank or all spaces')
        else:
            raise MissingParameterException('oid not provided')     
  
        
class ResourcesBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        result = {
            'err':False,
            'table' : self.getTable(),
            'nameMaxLength': Resource.NAME_MAXIMUM_LENGTH
            }
        return result
        
    def submit(self):
        name = self.sessionData.request.POST.get('name')
        amount = self.sessionData.request.POST.get('amount') 
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        result = {}
        error = False
        errorMessage = ""
        if Utils.isBlank(name):
            error = True
            errorMessage = "name not specified"
        elif not Utils.isNumeric(amount, False):
            error = True
            errorMessage = 'Quantity must be numeric'
        else:
            res = None
            try:
                res = self.of.getResource(name=name,org=org)
                if res:
                    result = ""
                    error = True
                    errorMessage = "There is already a resource named \"" + name + "\" in the database."
                else:
                    with transaction.atomic():
                        res = self.of.getNewResource(name, login.loginID, org)
                        res.setCount(amount)
                        res.save()
            except Exception as pe:
                error = True
                errorMessage = str(pe)
        if error:
            result = self.setup()
            result['err'] = True
            result['name'] = name
            result['amount'] = amount
            result['errMsg'] = errorMessage
            result['target']= Menu.LOCATIONS
        else:
            result = self.setup()
            result['err'] = False
            result['errMsg'] = errorMessage
            result['target']= Menu.LOCATIONS_BEAN
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    def getTable(self):
        org = self.sessionData.organization
        items = self.of.getResources(org=org,dbo=True)
        return self.multiColumnTableRows("Resources",
                size=5,
                items=items,
                style='class=listTable',
                dest="/vs/resourceEdit")
       
    
class SecurityGroupBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self, oid=None):
        error = False
        errorMessage = ""
        name = None
        level = None
        description = None
        name = None
        sg = None
        if not oid:
            oid = self.sessionData.request.GET.get('id')
        if not oid:
            error = True
            errorMessage='request did not include an ID'
        else:
            sg = self.of.getSecurityGroup(oid=oid,dbo=True)
            if not sg:
                error = True
                errorMessage = "no Security Group with ID: " + str(oid)
            else:
                name = sg.securityGroupName
                level = sg.level
                description = sg.securityGroupDescription
        result = {
            'err':error,
            'errorMessage':errorMessage,
            'oid': oid,
            'name': name,
            'level': level,
            'description': description,
            'availableTable': self.getAvailableTable(sg),
            'assignedTable': self.getAssignedTable(sg)
            }
        return result
        
    def submit(self):
        result = {}
        error = False
        errorMessage = ""
        request = self.sessionData.request
        action = request.POST.get('action')
        oid = request.POST.get('oid')
        name = request.POST.get('name')
        level = request.POST.get('level')
        description = request.POST.get('description')
        if not oid:
            error = True
            errorMessage = "no security group ID"
        else:
            login = self.sessionData.getCurrentLogin()
            org = self.sessionData.organization
            if action == 'Delete':
                sg = self.of.getSecurityGroup(oid=oid)
                sg.delete()
            else:
                self.sessionData.oid = oid
                if Utils.isBlank(name):
                    error = True
                    errorMessage = "name not specified"
                if Utils.isBlank(level):
                    error = True
                    errorMessage += " level not specified"
                if Utils.isBlank(description):
                    error = True
                    errorMessage += " description not specified"
            if not error:
                try:
                    sg = self.of.getSecurityGroup(oid=oid)
                    if not sg:
                        result = ""
                        error = True
                        errorMessage = "There is no security group with ID\"" + str(oid) + "\" in the database."
                    else:
                        changed = False
                        if sg.getSecurityGroupName() != name:
                            changed = True
                            sg.setSecurityGroupName(name)
                        if sg.getLevel() != int(level):
                            changed = True
                            sg.setLevel(int(level))
                        if sg.getSecurityGroupDescription() != description:
                            changed = True
                            sg.setSecurityGroupDescription(description)
                        if changed:
                            with transaction.atomic():
                                sg.save()
                except Exception as pe:
                    super().handleException(pe)
                    error = True
                    errorMessage = str(pe)
        if error:
            result = self.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
            result['target']= Menu.SECURITY_GROUPS
            print('SecurityGroupBean submit ' + str(result))
        else:
            result = self.setup()
            result['err'] = False
            result['errMsg'] = ''
            result['target']= Menu.SECURITY_GROUPS
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    def getAssignedTable(self, sg):
        if sg:
            privs = sg.privileges.all().order_by('privilegeName')
            return self.multiColumnTableRows("Assigned Privileges",
                    size=3,
                    items=privs,
                    height=250,
                    style='class=listTable',
                    dest="/vs/removeSecurityGroupPrivilege?sgid=" + str(sg.securityGroupID))
        else:
            return ''
    def getAvailableTable(self, sg):
        if sg:
            org = self.sessionData.organization
            privs = self.of.getAvailablePrivileges(sg, org, dbo=True)
            return self.multiColumnTableRows("Available Privileges",
                    size=3,
                    items=privs,
                    height=250,
                    style='class=listTable',
                    dest="/vs/addSecurityGroupPrivilege?sgid=" + str(sg.securityGroupID))
        else:
            return ''
    
   
    
class SecurityGroupsBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        result = {
            'err':False,
            'table' : self.getTable()
            }
        return result
        
    def submit(self):
        name = self.sessionData.request.POST.get('name')
        level = self.sessionData.request.POST.get('level')
        description = self.sessionData.request.POST.get('description')
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        result = {}
        error = False
        errorMessage = ""
        if Utils.isBlank(name):
            error = True
            errorMessage = "name not specified"
        if Utils.isBlank(level):
            error = True
            errorMessage += " level not specified"
        if Utils.isBlank(description):
            error = True
            errorMessage += " description not specified"
        if not error:
            sg = None
            try:
                sg = self.of.getSecurityGroup(name=name,org=org)
                if sg:
                    result = ""
                    error = True
                    errorMessage = "There is already a security group named \"" + name + "\" in the database."
                else:
                    with transaction.atomic():
                        nsg = self.of.getNewSecurityGroup(name, 
                                                          description, 
                                                          int(level), 
                                                          login.loginID, 
                                                          org)
                        nsg.save()
            except Exception as pe:
                super().handleException(pe)
                error = True
                errorMessage = str(pe)
        if error:
            result = self.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
            result['target']= Menu.SECURITY_GROUPS
        else:
            result = self.setup()
            result['err'] = False
            result['errMsg'] = errorMessage
            result['target']= Menu.SECURITY_GROUPS
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    def getTable(self):
        org = self.sessionData.organization
        sgs = self.of.getSecurityGroups(org,dbo=True)
        return self.multiColumnTableRows("Security Groups",
                size=5,
                items=sgs,
                style='class=listTable',
                dest="/vs/securityGroupEdit")
    
       
    
class SkillsBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        result = {
            'err':False,
            'table' : self.getTable(),
            'nameMaxLength': Skill.NAME_LENGTH
            }
        return result
        
    def submit(self):
        name = self.sessionData.request.POST.get('name')
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        result = {}
        error = False
        errorMessage = ""
        if Utils.isBlank(name):
            error = True
            errorMessage = "name not specified"
        else:
            skill = None
            try:
                skill = self.of.getSkill(name=name,org=org)
                if skill:
                    result = ""
                    error = True
                    errorMessage = "There is already a skill named \"" + name + "\" in the database."
                else:
                    with transaction.atomic():
                        skill = self.of.getNewSkill(name, login.loginID, org)
                        skill.save()
            except Exception as pe:
                super().handleException(pe)
                error = True
                errorMessage = str(pe)
        if error:
            result = self.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
            result['target']= Menu.SKILLS
        else:
            result = self.setup()
            result['err'] = False
            result['errMsg'] = errorMessage
            result['target']= Menu.SKILLS_BEAN
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    def getTable(self):
        org = self.sessionData.organization
        skills = self.of.getSkills(org,dbo=True)
        return self.multiColumnTableRows("Skills",
                size=5,
                items=skills,
                style='class=listTable',
                dest="/vs/skillEdit")
    
    
class SkillEditBean(DefaultBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def setup(self):
        result = {}
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = org.organizationID
        if isinstance(org, Organization):
            orgid = orgid.value
        oid = request.GET.get('id')
        #print('SkillEditBean setup ' + str(oid))
        if not oid:
            oid = self.sessionData.oid 
        skill = self.of.getSkill(oid=oid,dbo=True)
        result['oid'] = oid
        result['orgID'] = orgid
        result['name']=skill.skillName
        result['NameMaxLength']=255
        return result
    
    def getTaskStatusSelect(self,task):
        statuses = self.of.getTaskStatus(dbo=True)
        s = '\n<label for="taskStatus"><Task Status:/label>&nbsp'
        s += '\n<select name="taskStatus" id="taskStatus" size="1" required>' 
        s += '\n<option value=""'
        if not task.taskStatus_id:
            s += ' disabled selected '
        s += '>-- Please choose an option --</option>'
        for status in statuses:
            s += '\n<option value="'
            s += status.taskStatusID
            s += '"'
            if status.taskStatus_id == task.taskStatus_id:
                s += ' selected'
            s += '>'
            s += status.taskStatusDescription
            s += '</option>'
        s += '\n</select'
        return s
    
    def submit(self):
        request = self.sessionData.request
        oid = request.POST.get('oid')  
        action = request.POST.get('action') 
        name = request.POST.get('name') 
        #print('SkillEditBean oid ' + str(oid) + ' action ' + str(action) + ' name ' + str(name))
        if oid:
            if name and len(name.strip()) > 1:
                if action:
                    skill = ObjectFactory().getSkill(oid=oid)
                    if action == 'Save':
                        skill.setSkillName(name)
                        with transaction.atomic():
                            skill.save()
                    elif action == 'Delete':
                        with transaction.atomic():
                            skill.delete()
                    else:
                        raise InvalidArgumentException('action')
            else:
                raise MissingArgumentException('name must not be blank or all spaces')
        else:
            raise MissingParameterException('oid not provided')     

    
class SubprojectsBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        result = {
            'err':False,
            'table' : self.getTable()
            }
        return result
        
    def submit(self):
        projectsBean = ProjectsBean(self.sessionData.request)
        name = self.sessionData.request.POST.get('subprojectName')
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        parentID = self.sessionData.projectID
        result = {}
        error = False
        errorMessage = ""
        if Utils.isBlank(name):
            error = True
            errorMessage = "Subproject Name name not specified"
        else:
            proj = None
            parent = None
            try:
                parent = self.of.getProject(oid=parentID)
                proj = self.of.getProject(name=name,org=org)
                if not parent:
                    error = True
                    errorMessage = "Couldn't get parent project with id  " + str(parentID)
                elif proj:
                    error = True
                    errorMessage = "There is already a project named \"" + name + "\" in the database."
                else:
                    lid = login.loginID
                    if isinstance(lid,Attribute):
                        lid = lid.value
                    with transaction.atomic():
                        proj = self.of.getNewProject(name, lid, org, parent)
            except Exception as pe:
                super().handleException(pe)
                error = True
                errorMessage = str(pe)
        if error:
            result = projectsBean.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
        else:
            result = projectsBean.setup()
            result['err'] = False
            result['errMsg'] = None
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    def getTable(self):
        org = self.sessionData.organization
        items = self.of.getResources(org=org,dbo=True)
        return self.multiColumnTableRows("Resources",
                size=5,
                items=items,
                style='class=listTable',
                dest="/vs/resourceEdit")
  
  
class TaskEditBean(DefaultBean):  
    def __init__(self,request):
        super().__init__(request)
         
         
    def setup(self):
        result = {}
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = org.organizationID
        if isinstance(org, Organization):
            orgid = orgid.value
        oid = request.GET.get('id')
        #print('SkillEditBean setup ' + str(oid))
        projectID = request.GET.get('projectID')
        if not oid:
            oid = self.sessionData.oid 
        task = self.of.getTask(oid=oid,dbo=True)
        pts = task.plannedTaskStart
        if pts:
            pts = pts.strftime('%m/%d/%Y')
        ptf = task.plannedTaskFinish
        if ptf:
            ptf = ptf.strftime('%m/%d/%Y')
        ats = task.actualTaskStart
        if ats:
            ats = ats.strftime('%m/%d/%Y')
        atf = task.actualTaskFinish
        if atf:
            atf = atf.strftime('%m/%d/%Y')  
        ete = task.estimatedTaskEffort 
        ate = task.actualTaskEffort
        result['orgID'] = orgid
        result['oid'] = oid
        result['task'] = task
        result['taskSequence'] = task.taskSequence
        result['taskName'] = task.taskName
        result['status'] = self.getTaskStatusSelect(task, projectID)
        if pts:
            result['plannedTaskStart'] = pts
        if ptf:
            result['plannedTaskFinish'] = ptf
        if ete:
            result['estimatedTaskEffort'] = ete
        if ate:
            result['actualTaskEffort'] = ate
        if ats:
            result['actualTaskStart'] = ats
        if atf:
            result['actualTaskFinish'] = atf
        result['skills'] = self.getSkillSelect(task, org, projectID)
        result['teams'] =  self.getTeamSelect(task, org, projectID)
        result['volunteers'] = self.getVolunteersSelect(task, org,projectID)
        result['availableResourcesLinks'] = self.getAvailableResourcesLinks(task,org,projectID)
        result['assignedesources'] = self.getAssignedResources(task,org,projectID)
        result['activities'] = self.getActivities(task,org,projectID)
        result['subtasks'] = self.getsubtasks(task,org,projectID)
        return result
    
    def getsubtasks(self,task, org, projectID):
        result = ''
        if isinstance(task, Task):
            task = task.myDb
        sts = task.subtasks.all()
        #print('TaskEditBean getAvailableResources ' + str(resources))
        if sts:
            srtd = sorted(list(sts), key=lambda x: x.taskSequence)
            result = super().multiColumnTableRows2 (
                                title='Subtasks',
                                size=2,
                                height=140,
                                items=srtd,
                                #extra=" onclick='checkForModal(this);return false;'",
                                dest='taskEdit?cameFrom=task&taskID=' + str(task.taskID) + '&projectID=' + str(projectID))
        return result 
    
    
    def getActivities(self,task, org, projectID):
        result = ''
        acts = self.of.getActivities(task, org=org,dbo=True)
        #print('TaskEditBean getAvailableResources ' + str(resources))
        if acts:
            result = super().multiColumnTableRows2 (
                                title='Activities',
                                size=2,
                                height=140,
                                items=acts,
                                #extra=" onclick='checkForModal(this);return false;'",
                                dest='activityEdit?cameFrom=task&taskID=' + str(task.taskID) + '&projectID=' + str(projectID))
        return result 
    
    def getAssignedResources(self,task, org, projectID):
        result = ''
        resources = self.of.getAssignedProjectResources(org)
        #print('TaskEditBean getAvailableResources ' + str(resources))
        if resources:
            result = super().multiColumnTableRows2 (
                                title='Assigned Resources',
                                size=2,
                                height=140,
                                items=resources,
                                extra=" onclick='return checkForModal(this);'",
                                dest='releaseResource?cameFrom=task&taskID=' + str(task.taskID) + '&projectID=' + str(projectID))
        return result 
    
    def getAvailableResourcesLinks(self,task, org, projectID):
        result = ''
        resources = self.of.getAvailableProjectResources(org)
        #print('TaskEditBean getAvailableResourcesLinks ' + str(resources))
        if resources:
            result = super().multiColumnTableRows2 (
                                title='Available Resources',
                                size=2,
                                height=140,
                                items=resources,
                                extra=" onclick='return checkForModal(this);'",
                                dest='assignResource?cameFrom=task&taskID=' + str(task.taskID) + '&projectID=' + str(projectID))
        return result 
    
    def getVolunteersSelect(self,task, org, projectID):
        taskVolunteers = list(task.volunteers.all())
        volunteers = self.of.getVolunteers(org,dbo=True)
        s = '\n<label for="volunteers" sstyle="display: blockmargin-bottom: 5px">volunteers</label>&nbsp;'
        s += '\n<select name="volunteers" id="volunteers" multiple>'
        for vol in volunteers:
            sel = any(vol.volunteerID == sk.volunteerID for sk in taskVolunteers) 
            s += '\n<option value="'
            s += str(vol.volunteerID)
            s += '"'
            if sel:
                s += ' selected'
            s += '>'
            s += vol.__str__() 
            s += '</option>'
        s += '\n</select'
        return s
    
    
    def getTeamSelect(self,task, org, projectID):
        taskTeams = list(task.teams.all())
        teams = self.of.getTeams(org,dbo=True)
        s = '\n<label for="teams" style="display: blockmargin-bottom: 5px">Teams</label>&nbsp;'
        s += '\n<select name="teams" id="teams" multiple>'
        for team in teams:
            sel = any(team.teamID == sk.teamID for sk in taskTeams) 
            s += '\n<option value="'
            s += str(team.teamID)
            s += '"'
            if sel:
                s += ' selected'
            s += '>'
            s += str(team.teamName)
            s += '</option>'
        s += '\n</select'
        return s
    
    def getSkillSelect(self,task, org, projectID):
        taskSkills = list(task.skills.all())
        skills = self.of.getSkills(org,dbo=True)
        s = '\n<label for="taskSkills" style="display: blockmargin-bottom: 5px">Skills:</label>&nbsp;'
        s += '\n<select name="taskSkills" id="taskSkills" multiple>'
        for skill in skills:
            sel = any(skill.skillID == sk.skillID for sk in taskSkills) 
            s += '\n<option value="'
            s += str(skill.skillID)
            s += '"'
            if sel:
                s += ' selected'
            s += '>'
            s += str(skill.skillName)
            s += '</option>'
        s += '\n</select'
        return s
    
    def getTaskStatusSelect(self,task, projectID):
        statuses = self.of.getTaskStatuses(dbo=True)
        s = '\n<label for="taskStatus"><Task Status:/label>&nbsp'
        s += '\n<select name="taskStatus" id="taskStatus" size="1">' 
        s += '\n<option value=""'
        if not task.taskStatus_id:
            s += ' disabled selected '
        s += '>-- Please choose an option --</option>'
        for status in statuses:
            s += '\n<option value="'
            s += str(status.taskStatusID)
            s += '"'
            if status.taskStatusID == task.taskStatus_id:
                s += ' selected'
            s += '>'
            s += str(status.taskStatusDescription)
            s += '</option>'
        s += '\n</select'
        return s
    
    def submit(self):
        dirty = False
        oid = self.sessionData.oid
        projectID = self.sessionData.projectID
        org = self.sessionData.organization
        orgid = self.of.getOrgid(org)
        task = self.of.getTask(oid=oid, dbo=True)
        #print('taskEditBean submit ' + str(task))
        request = self.sessionData.request
        parms = request.POST.dict()
        #print(parms)
        parm = parms.get('Cancel')
        if parm:
            result = "/vs/projectEdit?id=" + str(projectID)
        else:
            parm = parms.get('addActivity')
            if parm:
                try:
                    actName = parms.get('activity')
                    act = DbActivity()
                    act.name = actName
                    lid = super().getCurrentLoginId()
                    act.activityCreateUser = lid
                    act.activityUpdateUser = lid
                    act.task_id = task.taskID
                    with transaction.atomic():
                        act.save()
                except Exception as err:
                    super().handleException(err) 
                
            parm = parms.get('addResource')
            if parm:
                try:
                    resName = parms.get('newResource')
                    resQty = parms.get('newResourceQuantity')
                    res = DbProjectResource()
                    res.name = resName
                    res.count = resQty
                    lid = super().getCurrentLoginId()
                    res.resourceCreateUser = lid
                    res.resourceUpdateUser = lid
                    res.organization_id = orgid
                    with transaction.atomic():
                        res.save()
                except Exception as err:
                    super().handleException(err)
                
            parm = parms.get('addSubtask')
            if parm:
                try:
                    seq = parms.get('newTaskSequence')
                    taskName = parms.get('subtask')
                    subtask = DbTask()
                    subtask.taskSequence=seq
                    subtask.taskName = taskName
                    lid = super().getCurrentLoginId()
                    subtask.taskCreateUser = lid
                    subtask.taskUpdateUser = lid
                    subtask.organization_id = orgid
                    subtask.parent_id=task.taskID
                    with transaction.atomic():
                        subtask.save()
                except Exception as err:
                    super().handleException(err)  
    
            sequence = parms.get('sequence')
            seq = int(sequence)
            #print('seq ' + str(seq))
            if sequence and seq != task.taskSequence:
                task.taskSequence = seq
                dirty = True
            #print('taskEditBean submit sequence ' + str(sequence))
            
            name = parms.get('name')    
            
            if name and name != task.taskName:
                task.taskName = name
                dirty = True
            #print('taskEditBean submit name ' + str(name))
                   
            statusID = parms.get('taskStatus')
            if statusID and int(statusID) !=  task.taskStatus_id:
                task.taskStatus_id = int(statusID)
                dirty = True
            #print('taskEditBean submit statusID ' + str(statusID))
            
            estimatedEffort = parms.get('estimatedEffort')
            if estimatedEffort:
                iEffort = int(estimatedEffort)
                if iEffort != task.estimatedTaskEffort:
                    task.estimatedTaskEffort = iEffort
                    dirty = True
            else:
                task.estimatedTaskEffort = None
                dirty = True
                
            plannedTaskStart = parms.get('plannedTaskStart')
            if plannedTaskStart:
                try:
                    pStart = DT.strptime(plannedTaskStart, "%m/%d/%Y").date()
                    if pStart != task.plannedTaskStart:
                        task.plannedTaskStart = pStart
                        dirty = True
                except:
                    raise Exception('Planned Task start  must be formatted mm/dd/yyyy')
            #print('taskEditBean submit plannedTaskStart ' + str(plannedTaskStart))
                
            plannedTaskFinish = parms.get('plannedTaskFinish')
            if plannedTaskFinish:
                try:
                    pFinish = DT.strptime(plannedTaskFinish, "%m/%d/%Y").date()
                    if pFinish != task.plannedTaskFinish:
                        task.plannedTaskFinish = pFinish
                        dirty = True
                except:
                    raise Exception('Planned task finish  must be formatted mm/dd/yyyy')
            
            actualTaskEffort = parms.get('actualTaskEffort')
            if actualTaskEffort:
                iEffort = int(actualTaskEffort)
                if iEffort != task.actualTaskEffort:
                    task.actualTaskEffort = iEffort
                    dirty = True
            else:
                task.actualTaskEffort = None
                dirty = True
                
            actualTaskStart = parms.get('actualTaskStart')
            if actualTaskStart:
                try:
                    pStart = DT.strptime(actualTaskStart, "%m/%d/%Y").date()
                    if pStart != task.actualTaskStart:
                        task.actualTaskStart = pStart
                        dirty = True
                except:
                    raise Exception('Actual Task start  must be formatted mm/dd/yyyy')
            #print('taskEditBean submit plannedTaskStart ' + str(plannedTaskStart))
                
            actualTaskFinish = parms.get('actualTaskFinish')
            if actualTaskFinish:
                try:
                    pFinish = DT.strptime(actualTaskFinish, "%m/%d/%Y").date()
                    if pFinish != task.actualTaskFinish:
                        task.actualTaskFinish = pFinish
                        dirty = True
                except:
                    raise Exception('Actual task finish  must be formatted mm/dd/yyyy')
            
            selectedSkills = request.POST.getlist('taskSkills')
            if len(selectedSkills) > 0:
                ids = []
                for s in selectedSkills:
                    ids.append(int(s))
                task.skills.set(ids)
                dirty = True
            elif len(task.skills.all()) > 0:
                task.skills.clear()
                dirty = True
                
            selectedTeams =  request.POST.getlist('teams')
            if len(selectedTeams) > 0:
                ids = []
                for s in selectedTeams:
                    ids.append(int(s))
                task.teams.set(ids)
                dirty = True
            elif len(task.teams.all()) > 0:
                task.teams.clear()
                dirty = True
                
            selectedVols =  request.POST.getlist('volunteers')
            if len(selectedVols) > 0:
                ids = []
                for s in selectedVols:
                    ids.append(int(s))
                task.volunteers.set(ids)
                dirty = True
            elif len(task.volunteers.all()) > 0:
                task.volunteers.clear()
                dirty = True
                
            if dirty:
                with transaction.atomic():
                    task.save()
    
            result = '/vs/taskEdit?id=' + str(oid) + '&projectID='+ str(projectID)
        #print(result)
        return result
        
class TasksBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def setup(self):
        pid = self.sessionData.request.GET.get('projectID')
        result = {
            'projectID': pid,
            'err': False,
            'tasksTable' : self.getTable(pid)
            }
        return result
        
    def submit(self):
        #print('Taskbean submit enter')
        result = {}
        error = False
        errorMessage = ""
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        pid = self.sessionData.request.POST.get('projectID')
        name = self.sessionData.request.POST.get('taskName')
        sequence = self.sessionData.request.POST.get('taskSequence')
        pid=self.sessionData.projectID
        if Utils.isBlank(name):
            #print('Taskbean submit blank name ' + str(name))
            error = True
            errorMessage = "name not specified"
        else:
            task = None
            try:
                task = self.of.getTask(name=name,org=org)
                if task:
                    #print('Taskbean submit dup ' + str(task))
                    result = ""
                    error = True
                    errorMessage = "There is already a task named \"" + name + "\" in the database."
                else:
                    with transaction.atomic():
                        #print('Taskbean submit')
                        lid = login.loginID
                        task = self.of.getNewTask(name, lid, org, pid, sequence)
                        #print('TaskBean submit ' + str(task))
            except Exception as e:
                super().handleException(e)
                error = True
                errorMessage = str(e)
        if error:
            result = self.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
        else:
            result = self.setup()
            result['err'] = False
            result['errMsg'] = None
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    def getTable(self, pid):
        org = self.sessionData.organization
        items = self.of.getTasks(org=org,sub=False,dbo=True)
        #print('TasksBean getTable ' + str(items))
        return self.multiColumnTableRows2("Tasks",
                size=5,
                items=items,
                style='class=listTable',
                dest="/vs/taskEdit?projectID=" + str(pid))
          
    
class TeamsBean(DefaultBean):
    
    def __init__(self,request):
        super().__init__(request)
        
    def submit(self):
        name = self.sessionData.request.POST.get('teamName')
        if not self.sessionData.context:
            self.sessionData.context = {}
        login = self.sessionData.getCurrentLogin()
        org = self.sessionData.organization
        result = {}
        error = False
        errorMessage = ""
        if Utils.isBlank(name):
            error = True
            errorMessage = "team name not specified"
        else:
            projectsBean = ProjectsBean(self.sessionData.request)
            team = None
            try:
                team = self.of.getTeam(name=name,org=org)
                if team:
                    result = ""
                    error = True
                    errorMessage = "There is already a team named \"" + name + "\" in the database."
                else:
                    lid = login.loginID
                    if isinstance(lid,Attribute):
                        lid = lid.value
                    with transaction.atomic():
                        team = self.of.getNewTeam(name, lid, org)
                        team.save()
            except Exception as pe:
                super().handleException(pe)
                error = True
                errorMessage = str(pe)
        if error:
            result = projectsBean.setup()
            result['err'] = True
            result['errMsg'] = errorMessage
        else:
            result = projectsBean.setup()
            result['err'] = False
            result['errMsg'] = errorMessage
        self.sessionData.context = result
        self.sessionData.currentLogin = login
        return result
    
    
class TeamEditBean(DefaultBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def setup(self):
        result = {}
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = self.of.getOrgid(org)
        tid = request.GET.get('id')
        #print('TeamEditBean setup ' + str(self.sessionData.projectID))
        team = self.of.getTeam(oid=tid)
        result['oid']= tid 
        result['name'] = team.getTeamName()
        result['orgID'] = orgid
        result['projectID'] = self.sessionData.projectID
        result['availableVols'] = self.getAvailableVolsTable(team)
        result['assignedVols'] = self.getAssignedVolsTable(team)
        return result
    
    def getAvailableVolsTable(self, team):
        vols = self.of.getAvailableVolunteers(team,dbo=True)
        return self.multiColumnTableRows2 (
                                title='Available Volunteers',
                                size=5,
                                height=400,
                                style='class="autoscroll400"',
                                items=vols,
                                dest='/vs/assignVolunteerToTeam?teamID=' + str(team.getTeamID())) 
        return ''
    
    def getAssignedVolsTable(self, team):
        vols = self.of.getAssignedVolunteers(team)
        return self.multiColumnTableRows2 (
                                title='Assigned Volunteers',
                                size=5,
                                height=400,
                                style='class="autoscroll400"',
                                items=vols,
                                dest='/vs/removeVolunteerFromTeam?teamID=' + str(team.getTeamID())) 
     
    def submit(self):
        request = self.sessionData.request
        oid = request.POST.get('oid')  
        action = request.POST.get('action') 
        name = request.POST.get('name') 
        #print('SkillEditBean oid ' + str(oid) + ' action ' + str(action) + ' name ' + str(name))
        if oid:
            if name and len(name.strip()) > 1:
                if action:
                    team = ObjectFactory().getTeam(oid=oid)
                    if action == 'Save':
                        team.setTeamName(name)
                        with transaction.atomic():
                            team.save()
                    elif action == 'Delete':
                        with transaction.atomic():
                            team.delete()
                    else:
                        raise InvalidArgumentException('action')
            else:
                raise MissingArgumentException('name must not be blank or all spaces')
        else:
            raise MissingParameterException('oid not provided')     

    
class VolunteerEditBean(AddressBean):
    
    def __init__(self, request):
        super().__init__(request)
        
    def add(self, context):
        request = self.sessionData.request
        result = context
        uid = super().getCurrentLoginId()
        org = self.sessionData.organization
        fName = request.POST.get('volFirst')
        lName = request.POST.get('volLast')
        hhid = request.POST.get('id')
        if hhid:
            try:
                hhid = int(hhid) 
                result['oid'] = hhid
                result['id'] = hhid
                self.sessionData.oid = hhid
            except:
                pass
        err=False
        errorMessage = ''
        if not fName or not fName.strip():
            err = True
            errorMessage = 'First name not a valid string'
        if not lName or not lName.strip():
            err = True
            errorMessage += '<br/>Last name not a valid string'
        if not super().isValidNumericString(hhid):
            err = True
            errorMessage = '<br/>household ID not a valid numeric string' 
        try:
            hhid = int(hhid)   
        except:
            err = True
            errorMessage = 'household ID not an integer'
        if not err:
            self.sessionData.oid = hhid
            hh = self.of.getHousehold(oid=hhid, dbo=True)
            if not hh:
                err = True
                errorMessage = 'no household with ID ' + str(hhid)
            else:
                result['oid'] = hhid
                for vol in hh.volunteers.all():
                    if vol.volunteerFirstName == fName and vol.volunteerLastName == lName:
                        err = True
                        errorMessage = 'household already has a volunteer named  ' + str(fName)\
                        + ' ' + str(lName)
                        break
                if not err:
                    self.of.createVolunteer(hh, uid, org, fName, lName)
        if err:
            result['err'] = True
            result['errMsg'] = errorMessage
        return result
                 
    def setup(self):
        result = {}
        request = self.sessionData.request
        org = self.sessionData.organization
        orgid = self.of.getOrgid(org)
        oid = request.GET.get('id')
        #print('LocationEditBean setup ' + str(oid))
        if not oid:
            oid = self.sessionData.oid
        else:
            self.sessionData.oid = oid 
        vol = self.of.getVolunteer(oid=oid,dbo=True)
        #print('LocationEditBean setup ' + str(loc))
        result['oid'] = oid
        result['firstName'] = vol.volunteerFirstName
        result['lastName'] = vol.volunteerLastName
        result['orgID'] = orgid
        return result
     
    def submit(self):
        request = self.sessionData.request
        oid = request.POST.get('oid')  
        action = request.POST.get('action') 
        name = request.POST.get('name') 
        #print('LocationEditBean oid ' + str(oid) + ' action ' + str(action) + ' name ' + str(name))
        if oid:
            if name and len(name.strip()) > 1:
                if action:
                    loc = self.of.getLocation(oid=oid)
                    if action == 'Save':
                        loc.setLocationName(name)
                        with transaction.atomic():
                            loc.save()
                    elif action == 'Delete':
                        with transaction.atomic():
                            loc.delete()
                    else:
                        raise InvalidArgumentException('action')
            else:
                raise MissingArgumentException('name must not be blank or all spaces')
        else:
            raise MissingParameterException('oid not provided')     
 