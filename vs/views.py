from django.db.models import F
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages
from django.urls import reverse
from django.db import IntegrityError, transaction
from django.views import generic, View
from loguru import logger
from django.utils import timezone
import traceback
from vs.models import *
from vscode.base.business_objects import *
from vscode.utils.utils import ValuesHolder, Utils
from vs.bean.beans import *
from vscode.loader.loaders import LoaderManager


def dashboard_view(request):
    return render(request, "dashboard.html")


def initial(request):
    result = "vs/loginHtml"
    if len(DbStateCode.objects.all()) == 0:
        LoaderManager().load()
    sd = SessionData()
    if not sd.organization:
        # print(len(sd.orgs))
        result = 'vs/organizationSelect'
    return redirect(result)


def logout(request):
        ValuesHolder.setCurrentLogin(None)
        SessionData().currentLogin = None
        SessionData().organization = None
        SessionData().currentLoginPrivileges = []
        return render(request, "vs/login.html") 
                   
            
class ActivityEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = ActivityEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/activityEdit.html", context)          
   
        
class ActivityUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('OrganizationUpdateView')
        oid = request.POST.get('oid')
        projectID = request.POST.get('projectID')
        taskID = request.POST.get('taskID')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ActivityEditBean(request)
        try: 
            with transaction.atomic():
                bean.submit()
            return redirect('/vs/taskEdit?id=' + str(taskID) + '&projectID=' + str(projectID))
        except Exception as err: 
            bean = OrganizationEditBean(request)
            context = bean.setup(oid)
            context['oid'] = oid
            context['projectID'] = projectID
            context['taskID'] = taskID                          
            context['err'] = True 
            context['errMsg'] = str(err)
            # print('OrganizationUpdateView handling err')
            return render(request, "vs/activityEdit.html", context)

          
class AddHouseholdView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        #print('AddHouseholdView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = HouseholdsBean(request)
        try: 
            with transaction.atomic():
                context = bean.submit(request)
            if context.get('err'):
                emsg = context.get('errorMessage')           
                context = bean.setup()
                context['err'] = True
                context['errMsg'] = emsg
                result = render(request, 'vs/households.html', context)
                #print('AddHouseholdView no except'  + str(context))
                return result
            return redirect('/vs/households')
        except Exception as err: 
            context = bean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            #print('AddHouseholdView except'  + str(context))
            return render(request, 'vs/households.html', context)
  
          
class AddLocationView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = LocationsBean(request)
        try: 
            with transaction.atomic():
                context = bean.submit()
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = bean.setup()
                context['err'] = True
                context['errMsg'] = emsg
                result = render(request, 'vs/locations.html', context)
                # print('AddLocationView no except'  + str(result))
                return result
            return redirect('/vs/locations')
        except Exception as err: 
            context = bean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddLocationView except'  + str(context))
            return render(request, 'vs/locations.html', context)
  
                     
class AddLoginView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = LoginsBean(request)
        try: 
            with transaction.atomic():
                context = bean.submit()
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = bean.setup()
                context['err'] = True
                context['errMsg'] = emsg
                result = render(request, 'vs/loginList.html', context)
                # print('AddLocationView no except'  + str(result))
                return result
            return redirect('/vs/logins')
        except Exception as err: 
            context = bean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddLocationView except'  + str(context))
            return render(request, 'vs/loginList.html', context)
  
                    
class AddProjectView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        oid = request.POST.get('oid')
        name = request.POST.get('name')
        finishDate = request.POST.get('finishDate')
        startDate = request.POST.get('startDate')
        
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ProjectsBean(request)
        try: 
            context = bean.submit()
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = bean.setup()
                context['err'] = True
                context['errMsg'] = emsg
                context['name'] = name
                context['oid'] = oid
                context['finishDate'] = finishDate
                context['startDate'] = startDate
                result = render(request, 'vs/projects.html', context)
                # print('AddLocationView no except'  + str(result))
                return result
            return redirect('/vs/projects')
        except Exception as err: 
            context = bean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            context['name'] = name
            context['oid'] = oid
            context['finishDate'] = finishDate
            context['startDate'] = startDate
            # print('AddLocationView except'  + str(context))
            return render(request, 'vs/projects.html', context)
   
                    
class AddOrganizationView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('AddOrganizationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = OrganizationsBean(request)
        try: 
            with transaction.atomic():
                context = bean.submit()
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = bean.setup()
                context['err'] = True
                context['errMsg'] = emsg
                result = render(request, 'vs/organizations.html', context)
                # print('AddOrganizationView no except'  + str(result))
                return result
            return redirect('/vs/organizations')
        except Exception as err: 
            context = bean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddOrganizationView except'  + str(context))
            return render(request, 'vs/organizations.html', context)
        
           
class AddProjectResourceView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        projBean = ProjectsBean(request)
        bean = ProjectResourcesBean(request)
        try: 
            with transaction.atomic():
                context = bean.submit()
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = projBean.setup()
                context['err'] = True
                context['errMsg'] = emsg
                result = render(request, 'vs/projects.html', context)
                # print('AddLocationView no except'  + str(result))
                return result
            return redirect('/vs/projects')
        except Exception as err: 
            context = projBean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddLocationView except'  + str(context))
            return render(request, 'vs/projects.html', context)
     
                    
class AddResourceView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ResourcesBean(request)
        try: 
            with transaction.atomic():
                context = bean.submit()
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = bean.setup()
                context['err'] = True
                context['errMsg'] = emsg
                result = render(request, 'vs/resources.html', context)
                # print('AddLocationView no except'  + str(result))
                return result
            return redirect('/vs/locations')
        except Exception as err: 
            context = bean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddLocationView except'  + str(context))
            return render(request, 'vs/resources.html', context)
          
          
class AddSecurityGroupPrivilegeView(View):
    def __init__(self):
        super().__init__()
        self.of = ObjectFactory()

    def get(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        sgid = request.GET.get('sgid')
        oid = request.GET.get('id')
        sg = self.of.getSecurityGroup(oid=sgid, dbo=True)
        priv = self.of.getPrivilege(oid=oid, dbo=True)
        if sg and priv:
            sg.privileges.add(priv)
        sgb = SecurityGroupBean(request)
        context = sgb.setup(sgid)
        tgt = 'vs/securityGroupEdit.html'
        return render(request, tgt, context)
         
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)        
     
           
class AddSkillView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('AddskillView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = SkillsBean(request)
        try: 
            with transaction.atomic():
                context = bean.submit()
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = bean.setup()
                context['err'] = True
                context['errMsg'] = emsg
                result = render(request, 'vs/skills.html', context)
                # print('AddskillView no except'  + str(result))
                return result
            return redirect('/vs/skills')
        except Exception as err: 
            context = bean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddskillView except'  + str(context))
            return render(request, 'vs/skills.html', context)
          
                    
class AddSubprojectView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = SubprojectsBean(request)
        projBean = ProjectsBean(request)
        oid = request.POST.get('oid')
        cameFromProjectEdit = request.POST.get('cameFromProjectEdit')
        toProjectEdit = False 
        if cameFromProjectEdit and cameFromProjectEdit.lower() == 'true':
            toProjectEdit = True
        # print('AddSubprojectView ' + str(toProjectEdit) + ' ' + str(cameFromProjectEdit))
        try: 
            context = bean.submit()
            tgt = '/vs/projects'
            if toProjectEdit:
                tgt = '/vs/projectEdit?id=' + str(oid)
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = projBean.setup()
                context['oid'] = oid
                context['err'] = True
                context['errMsg'] = emsg
                if toProjectEdit:
                    tgt = 'vs/projectEdit.html'
                result = render(request, tgt, context)
                # print('AddLocationView no except'  + str(result))
                return result
            return redirect(tgt)
        except Exception as err:
            # projBean.handleException(err)            
            context = projBean.setup()
            context['oid'] = oid
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddLocationView except'  + str(context))
            if toProjectEdit:
                tgt = 'vs/projectEdit.html'
            else:
                tgt = 'vs/projects.html'
            return render(request, tgt, context)
 
                    
class AddTaskView(View):
    def __init__(self):
        super().__init__()

    def post(self, request, *args, **kwargs):
        # print('AddOrganizationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = TasksBean(request)
        try: 
            context = bean.submit()
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = bean.setup()
                context['err'] = True
                context['errMsg'] = emsg
                result = render(request, 'vs/tasks.html', context)
                # print('AddOrganizationView no except'  + str(result))
                return result
            return redirect('/vs/tasks')
        except Exception as err: 
            context = bean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddOrganizationView except'  + str(context))
            return render(request, 'vs/tasks.html', context)
    
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
     
   
class AddTeamView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = TeamsBean(request)
        projBean = ProjectsBean(request)
        oid = request.POST.get('oid')
        cameFromProjectEdit = request.POST.get('cameFromProjectEdit')
        toProjectEdit = False 
        if cameFromProjectEdit and cameFromProjectEdit.lower() == 'true':
            toProjectEdit = True
        # print('AddTeamView ' + str(toProjectEdit) + ' ' + str(cameFromProjectEdit))
        try: 
            context = bean.submit()
            tgt = '/vs/projects'
            if toProjectEdit:
                tgt = '/vs/projectEdit?id=' + str(oid)
            if context.get('err'):
                emsg = context.get('errMsg')           
                context = projBean.setup()
                context['oid'] = oid
                context['err'] = True
                context['errMsg'] = emsg
                if toProjectEdit:
                    tgt = '/vs/projectEdit.html'
                else:
                    tgt = '/vs/projects'
                result = render(request, tgt, context)
                # print('AddLocationView no except'  + str(result))
                return result
            return redirect(tgt)
        except Exception as err:
            projBean.handleException(err)            
            context = projBean.setup()
            context['oid'] = oid
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddLocationView except'  + str(context))
            if toProjectEdit:
                tgt = '/vs/projectEdit.html'
            else:
                tgt = '/vs/projects.html'
            return render(request, tgt, context)
  
                    
class AddVolunteerView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = VolunteerEditBean(request)
        rtn = 'vs/householdEdit'
        rtnEnd = ''
        cfHH = request.POST.get('cameFromHouseholds')
        cfHome = request.POST.get('cameFromHome')
        hhid = request.POST.get('id')
        if hhid:
            try:
                f = float(hhid)
                bean.sessionData.oid = int(hhid)
                context = HouseholdEditBean(request).setup()
            except:
                pass
        try: 
            rtn += '?id='
            rtn += str(hhid)
            if cfHH and cfHH.lower() == 'true':
                cfHH = True
            else:
                cfHH = False
            if cfHH:
                rtnEnd += '&cameFromHouseholds="true"'
            elif cfHome:
                rtnEnd += '&cameFromHome="true"'
            with transaction.atomic():
                context = bean.add(context)
            if context.get('err'):
                emsg = context.get('errMsg') 
                context['oid'] = hhid
                context['camefrom'] = rtnEnd
                context['err'] = True
                context['errMsg'] = emsg
                rtn = 'vs/householdEdit.html' 
                result = render(request, rtn , context)
                #print('AddVolunteerView '  + str(context))
                return result
            return redirect(rtn)
        except Exception as err: 
            bean.handleException(err)
            context = bean.setup()
            context['err'] = True
            context['errMsg'] = str(err)
            # print('AddLocationView except'  + str(context))
            return render(request, '/vs/householdEdit.html?id=' + str(hhid) + rtnEnd, context)
          
   
class AssignResourceView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        sd = SessionData()
        sd.err = False
        sd.errorMessage = None
        bean = ProjectEditBean(request)
        taskID = request.GET.get('taskID')
        resourceID = request.GET.get('id') 
        qty = int(request.GET.get('qty'))
        try:
            bean.of.addResourceToTask(resourceID, taskID, qty)
            return redirect('/vs/taskEdit?id=' + str(taskID))
        except Exception as err:
            bean.handleException(err) 
            context = bean.setup()         
            context['err'] = True
            context['errMsg'] = str(err)
            tgt = 'vs/projectEdit.html'
            return render(request, tgt, context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)
 
 
class AssignVolunteerToTeamView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        sd = SessionData()
        sd.err = False
        sd.errorMessage = None
        bean = TeamEditBean(request)
        teamID = request.GET.get('teamID')
        volunteerID = request.GET.get('id')
        try:
            vol = bean.of.getVolunteer(oid=volunteerID, dbo=True)
            print('AssignVolunteerToTeamView teamID = ' + str(teamID))
            team = bean.of.getTeam(oid=teamID, dbo=True)
            team.volunteers.add(vol)
            team.save()
            return redirect('/vs/teamEdit?id=' + str(teamID))
        except Exception as err:
            bean.handleException(err) 
            context = bean.setup()         
            context['err'] = True
            context['errMsg'] = str(err)
            tgt = 'vs/teamEdit.html'
            return render(request, tgt, context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)
 
        
class AssignTeamView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        sd = SessionData()
        sd.err = False
        sd.errorMessage = None
        bean = ProjectEditBean(request)
        projectID = request.GET.get('projectID')
        teamID = request.GET.get('id')
        try:
            proj = bean.of.getProject(oid=projectID, dbo=True)
            team = bean.of.getTeam(oid=teamID, dbo=True)
            proj.teams.add(team)
            proj.save()
            return redirect('/vs/projectEdit?id=' + str(projectID))
        except Exception as err:
            bean.handleException(err) 
            context = bean.setup()         
            context['err'] = True
            context['errMsg'] = str(err)
            tgt = 'vs/projectEdit.html'
            return render(request, tgt, context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)
 
                
class ConfigurablePropertiesView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ConfigurablePropertiesBean(request)
        context = bean.setup()
        return render(request, "vs/configurableProperties.html", context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs) 
    
                
class ConfigurablePropertiesUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('ConfigurablePropertiesView')
        oid = request.POST.get('oid')
        SessionData().oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ConfigurablePropertiesBean(request)
        try: 
            with transaction.atomic():
                bean.submit(request)
            return redirect('/vs/configurableProperties')
        except Exception as err:
            # traceback.print_exc()   
            context = bean.setup()
            context['oid'] = oid                  
            context['err'] = True 
            context['errMsg'] = str(err)
            # print('LocationUpdateView handling err')
            return render(request, "vs/ConfigurableProperties.html", context)
        
class DummyView(View):
    def __init__(self):
        super().__init__()
        
    def post(self, request, *args, **kwargs):
        return render(request, "vs/dummy.html")
    
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)


class HelpView(View):
    def __init__(self):
        super().__init__()
        
    def post(self, request, *args, **kwargs):
        bean = HelpBean(request)
        return render(request, bean.getURL())
    
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)

         
class Home(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        context = {}
        try:
            bean = HomeBean(request)
            if bean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
            context = bean.setup()
        except NeedOrganizationException:
            return redirect("/vs/organizationSelect")
        return render(request, "vs/home.html", context)
 
            
class HouseholdEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = HouseholdEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/householdEdit.html", context)
   
         
class HouseholdsView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        bean = HouseholdsBean(request)
        if HomeBean(request).isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        context = bean.setup()
        return render(request, "vs/households.html", context)        
   
                
class HouseholdUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('LocationUpdateView')
        oid = request.POST.get('oid')
        SessionData().oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = HouseholdEditBean(request)
        cfHouse = None
        cfHome = None
        try: 
            with transaction.atomic():
                bean.submit()
                cfHouse = request.POST.get('cameFromHouseholds')
                cfHome = request.POST.get('cameFromHome')
            qryStr = '?cameFromHouseholds='
            if cfHouse and cfHouse.lower() == 'true':
                qryStr = "true"
            else:  
                qryStr += 'false'
            qryStr += '&cameFromHome='
            if cfHome and cfHome.lower() == 'true':
                qryStr = "true"
            else:  
                qryStr += 'false'
                
            return redirect('/vs/households' + qryStr)
        except Exception as err:
            traceback.print_exc()   
            context = bean.setup()
            context['oid'] = oid                      
            context['err'] = True 
            context['errMsg'] = str(err)
            # print('LocationUpdateView handling err')
            return render(request, "vs/resourceEdit.html", context)
    
            
class LocationEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = LocationEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/locationEdit.html", context)
   
                
class LocationsView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = LocationsBean(request)
        context = bean.setup()
        return render(request, "vs/locations.html", context)
 
                
class LocationUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('LocationUpdateView')
        oid = request.POST.get('oid')
        SessionData().oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = LocationEditBean(request)
        try: 
            with transaction.atomic():
                bean.submit()
            return redirect('/vs/locations')
        except Exception as err:
            # traceback.print_exc()   
            context = bean.setup()
            context['oid'] = oid                  
            context['err'] = True 
            context['errMsg'] = str(err)
            context['nameMaxLength'] = Location.NAME_LENGTH
            # print('LocationUpdateView handling err')
            return render(request, "vs/locationEdit.html", context)


class LoginView(View):
    def __init__(self):
        super().__init__()

    def post(self, request, *args, **kwargs):
        login = request.POST.get('login')
        pwd = request.POST.get('password')
        try:
            LoginBean(request).attempt(login, pwd)
            # print(target)
            return redirect('/vs/home')
        except InvalidPasswordException:
            msg = 'The password is invalid'
            messages.info(request, msg)
            logger.opt(exception=True).debug(msg)
        except AccountLockedException:
            msg = 'Your account is locked. Contact the administrator at ext 9900'
            messages.info(request, msg)
            logger.opt(exception=True).debug(msg)
        except AccountExpiredException:
            msg = 'Your pasword has expired. You must change it'
            messages.info(request, msg)
            logger.opt(exception=True).debug(msg)
        except:
            msg = 'A system error occurred. Contact the administrator at ext 9900'
            messages.error(request, msg)
            logger.opt(exception=True).error(msg)
            return redirect("/vs/login.html")
        else:
            logger.opt(exception=True).error('login failed')
            msg = 'No such login is defined'
            messages.error(request, msg)
        return redirect(request, "vs/login.html")
    
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
                
class LoginsView(View):
    def __init__(self):
        super().__init__()

    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = LoginsBean(request)
        context = bean.setup()
        return render(request, "vs/loginList.html", context)
        
                
class LoginEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = LoginEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/loginEdit.html", context)

             
class LoginUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('LocationUpdateView')
        oid = request.POST.get('oid')
        SessionData().oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = LoginEditBean(request)
        try: 
            with transaction.atomic():
                bean.submit()
            return redirect('/vs/logins')
        except Exception as err:
            traceback.print_exc()   
            context = []
            context['oid'] = oid                  
            context['err'] = True 
            context['errMsg'] = 'Exceptiion: ' + str(err)
            print('LoginUpdateView handling err')
            return render(request, "vs/loginEdit.html", context)

                  
class OrganizationEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = OrganizationEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/OrganizationEdit.html", context)
   
        
class OrganizationsView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = OrganizationsBean(request)
        context = bean.setup()
        return render(request, "vs/organizations.html", context)
            
        
class OrganizationSelectView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return redirect('vs/volunteerHome')
        except NeedOrganizationException:
            pass
        bean = OrganizationSelectionBean(request)
        context = bean.setup()
        # print(context)
        return render(request, "vs/organizationSelect.html", context)
          
          
class OrganizationSelectedView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            pass
        bean = OrganizationSelectionBean(request)
        bean.submit()
        return  render(request, "vs/login.html")
   
        
class OrganizationUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('OrganizationUpdateView')
        oid = request.POST.get('oid')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = OrganizationUpdateBean(request)
        try: 
            with transaction.atomic():
                bean.submit()
            return redirect('/vs/organizations')
        except Exception as err: 
            bean = OrganizationEditBean(request)
            context = bean.setup(oid)
            context['oid'] = oid                  
            context['err'] = True 
            context['errMsg'] = str(err) + ' bug'
            # print('OrganizationUpdateView handling err')
            return render(request, "vs/organizationEdit.html", context)

                
class PrivilegesView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = PrivilegesBean(request)
        context = bean.setup()
        return render(request, "vs/privileges.html", context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)
    
            
class ProjectEditView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = ProjectEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/projectEdit.html", context)
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
                  
class ProjectsView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ProjectsBean(request)
        context = bean.setup()
        return render(request, "vs/projects.html", context)

                
class ProjectUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        sd = SessionData()
        # print('LocationUpdateView')
        oid = request.POST.get('oid')
        name = request.POST.get('name')
        startDate = request.POST.get('startDate')
        finishDate = request.POST.get('finishDate')
        sd.oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ProjectEditBean(request)
        try: 
            bean.submit()
            # print('ProjectUpdateView handling success')
            tgt = '/vs/projects'
            if sd.cameFromProjectEdit:
                tgt = '/vs/projectEdit?id=' + str(sd.projectID)
            return redirect(tgt)
        except Exception as err:
            # traceback.print_exc()   
            context = bean.setup(oid)
            context['oid'] = oid  
            context['name'] = name     
            context['startDate'] = startDate
            context['finishDate'] = finishDate                       
            context['err'] = True 
            context['errMsg'] = repr(err)
            # print('ProjectUpdateView handling err ' + str(context))
            return render(request, "vs/projectEdit.html", context)
 
            
class ProjectResourceEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = ProjectResourceEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/projectResourceEdit.html", context)

                
class ProjectResourceUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('LocationUpdateView')
        oid = request.POST.get('oid')
        name = request.POST.get('name')
        amount = request.POST.get('amount')
        SessionData().oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ProjectResourceEditBean(request)
        try: 
            bean.submit()
            return redirect('/vs/projects')
        except Exception as err:
            traceback.print_exc()   
            context = bean.setup()
            context['oid'] = oid  
            context['name'] = name     
            context['amount'] = amount                     
            context['err'] = True 
            context['errMsg'] = str(err)
            # print('LocationUpdateView handling err')
            return render(request, "vs/projectResourceEdit.html", context)
 
   
class ReleaseResourceView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        sd = SessionData()
        sd.err = False
        sd.errorMessage = None
        bean = ProjectEditBean(request)
        taskID = request.GET.get('taskID')
        resourceID = request.GET.get('id') 
        qty = int(request.GET.get('qty'))
        try:
            bean.of.releaseTaskResource(resourceID, taskID, qty)
            return redirect('/vs/taskEdit?id=' + str(taskID))
        except Exception as err:
            bean.handleException(err) 
            context = bean.setup()         
            context['err'] = True
            context['errMsg'] = str(err)
            tgt = 'vs/projectEdit.html'
            return render(request, tgt, context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)

           
class RemoveSecurityGroupPrivilegeView(View):
    def __init__(self):
        super().__init__()
        self.of = ObjectFactory()

    def get(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        sgid = request.GET.get('sgid')
        oid = request.GET.get('id')
        sg = self.of.getSecurityGroup(oid=sgid, dbo=True)
        priv = self.of.getPrivilege(oid=oid, dbo=True)
        if sg and priv:
            sg.privileges.remove(priv)
        sgb = SecurityGroupBean(request)
        context = sgb.setup(sgid)
        tgt = 'vs/securityGroupEdit.html'
        return render(request, tgt, context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)        
     
   
class RemoveVolunteerFromTeamView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        sd = SessionData()
        sd.err = False
        sd.errorMessage = None
        bean = TeamEditBean(request)
        volID = request.GET.get('id')
        teamID = request.GET.get('teamID')
        try:
            team = bean.of.getTeam(oid=teamID, dbo=True)
            vol = bean.of.getVolunteer(oid=volID,dbo=True)
            team.volunteers.remove(vol)
            team.save()
            return redirect('/vs/teamEdit?id=' + str(teamID))
        except Exception as err:
            bean.handleException(err) 
            context = bean.setup()         
            context['err'] = True
            context['errMsg'] = str(err)
            tgt = 'vs/teamEdit.html'
            return render(request, tgt, context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)

                 
class ResourceEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = ResourceEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/resourceEdit.html", context)
   
               
class ResourcesView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ResourcesBean(request)
        context = bean.setup()
        return render(request, "vs/resources.html", context)

                
class ResourceUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('LocationUpdateView')
        oid = request.POST.get('oid')
        name = request.POST.get('name')
        amount = request.POST.get('amount')
        SessionData().oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = ResourceEditBean(request)
        try: 
            with transaction.atomic():
                bean.submit()
            return redirect('/vs/resources')
        except Exception as err:
            # traceback.print_exc()   
            context = bean.setup()
            context['oid'] = oid  
            context['name'] = name     
            context['amount'] = amount                     
            context['err'] = True 
            context['errMsg'] = str(err)
            # print('LocationUpdateView handling err')
            return render(request, "vs/resourceEdit.html", context)
  
                
class SecurityGroupEditView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = SecurityGroupBean(request)
        context = bean.setup()
        #print('SecurityGroupEditView ' + str(context))
        return render(request, "vs/securityGroupEdit.html", context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs) 
    
         
                
class SecurityGroupsView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = SecurityGroupsBean(request)
        context = bean.setup()
        return render(request, "vs/securityGroups.html", context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs) 

                
class SecurityGroupUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('LocationUpdateView')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = SecurityGroupBean(request)
        try: 
            bean.submit()
            return redirect('/vs/securityGroups')
        except Exception as err:
            traceback.print_exc()   
            context = bean.setup()                  
            context['err'] = True 
            context['errMsg'] = str(err)
            # print('LocationUpdateView handling err')
            return render(request, "vs/securityGroupEdit.html", context)
    
            
class SkillEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = SkillEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/skillEdit.html", context)
   
                
class SkillsView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = SkillsBean(request)
        context = bean.setup()
        return render(request, "vs/skills.html", context)
      
                
class SkillUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('OrganizationUpdateView')
        oid = request.POST.get('oid')
        SessionData().oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = SkillEditBean(request)
        try: 
            with transaction.atomic():
                bean.submit()
            return redirect('/vs/skills')
        except Exception as err: 
            context = bean.setup()
            context['oid'] = oid                  
            context['err'] = True 
            context['errMsg'] = str(err) 
            # print('OrganizationUpdateView handling err')
            return render(request, "vs/skillEdit.html", context)

        
class TasksView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = TasksBean(request)
        context = bean.setup()
        #print('TasksView ' + str(context))
        return render(request, "vs/tasks.html", context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)
                  
            
class TaskEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = TaskEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/taskEdit.html", context)
     
                
class TaskUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('OrganizationUpdateView')
        oid = request.POST.get('oid')
        SessionData().oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = TaskEditBean(request)
        try: 
            whereToGo = bean.submit()
            # print(whereToGo)
            return redirect(whereToGo)
        except Exception as err: 
            context = bean.setup()
            context['oid'] = oid                  
            context['err'] = True 
            context['errMsg'] = str(err) 
            # print('OrganizationUpdateView handling err')
            return render(request, "vs/taskEdit.html", context)
        
            
class TeamEditView(View):
    def __init__(self):
        super().__init__()
    
    def post(self, request, *args, **kwargs):
        return  self.get(request, *args, **kwargs)
    
    def get(self, request, *args, **kwargs):
        try:
            hBean = HomeBean(request)
            if hBean.isVolunteerUser():
                return render(request, 'vs/volunteerHome')
        except NeedOrganizationException:
            bean = OrganizationSelectionBean(request)
            context = bean.setup()
            return render(request, "vs/organizationSelect.html", context)
        bean = TeamEditBean(request)
        context = bean.setup()                  
        return  render(request, "vs/teamEdit.html", context)
     
                
class TeamUpdateView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        # print('OrganizationUpdateView')
        oid = request.POST.get('oid')
        projectID = SessionData().projectID
        SessionData().oid = oid
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        bean = TeamEditBean(request)
        try: 
            bean.submit()
            return redirect('/vs/projects')
        except Exception as err: 
            context = bean.setup()
            context['oid'] = oid                  
            context['err'] = True 
            context['errMsg'] = str(err) 
            # print('OrganizationUpdateView handling err')
            return render(request, "vs/teamEdit.html", context)

   
class UnassignTeamView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        # print('AddLocationView post')
        hBean = HomeBean(request)
        if hBean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        sd = SessionData()
        sd.err = False
        sd.errorMessage = None
        bean = ProjectEditBean(request)
        projectID = request.GET.get('projectID')
        teamID = request.GET.get('id')
        try:
            proj = bean.of.getProject(oid=projectID, dbo=True)
            team = bean.of.getTeam(oid=teamID, dbo=True)
            proj.teams.remove (team)
            proj.save()
            return redirect('/vs/projectEdit?id=' + str(projectID))
        except Exception as err:
            bean.handleException(err) 
            context = bean.setup()         
            context['err'] = True
            context['errMsg'] = str(err)
            tgt = 'vs/projectEdit.html'
            return render(request, tgt, context)
    
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)
      
                    
class UtilitiesView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        context = {}
        return  render(request, "vs/utilities.html", context)
     
    def post(self, request, *args, **kwargs):
        return self.get(request, *args, **kwargs)
     
      
class VolunteersView(View):
    def __init__(self):
        super().__init__()

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        bean = HomeBean(request)
        if bean.isVolunteerUser():
            return render(request, 'vs/volunteerHome')
        context = bean.setup()
        return render(request, "vs/volunteers.html", context)
