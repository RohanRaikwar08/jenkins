from django.shortcuts import render

from .base_ctl import BaseCtl
from ..service.employee_service import EmployeeService


class EmployeeListCtl(BaseCtl):

    def request_to_form(self, request):
        self.form['employee_id'] = request.POST.get('employee_id','')

    def display(self, request,params = {}):
        employee_list = self.get_service().search(self.form)
        self.form['list'] = employee_list
        return render(request, self.get_template(), {"form": self.form})

    def submit(self, request,params = {}):

        if request.POST.get('operation', '') == "next":
            self.form['page_no'] = int(request.POST['pageNo'])
            self.form['page_no'] += 1
        if request.POST.get('operation', '') == "previous":
            self.form['page_no'] = int(request.POST['pageNo'])
            self.form['page_no'] -= 1
        if request.POST.get('operation', '') == "search":
            self.form['page_no'] = 1

        employee_list = self.get_service().search(self.form)
        self.form['list'] = employee_list

        return render(request, self.get_template(), {"form": self.form})

    def get_service(self):
        return EmployeeService()

    def get_template(self):
        return 'employeelist.html'