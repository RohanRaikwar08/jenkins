from django.shortcuts import render

from .base_ctl import BaseCtl
from ..models import Employee
from ..service.employee_service import EmployeeService
from ..utility.data_validator import DataValidator


class EmployeeCtl(BaseCtl):

    def input_validation(self, request):
        input_error = self.form.get("input_error")
        input_error['error'] = False
        if (DataValidator.is_null(request.POST.get("attendance_id", ''))):
            input_error['attendance_id'] = 'Attendance Id is required'
            input_error['error'] = True
        if (DataValidator.is_null(request.POST.get("employee_id", ''))):
            input_error['employee_id'] = 'Employee Id is required'
            input_error['error'] = True
        if (DataValidator.is_null(request.POST.get("date", ''))):
            input_error['date'] = 'Date is required'
            input_error['error'] = True
        if (DataValidator.is_null(request.POST.get("checkIn", ''))):
            input_error['checkIn'] = 'CheckIn time is required'
            input_error['error'] = True
        if (DataValidator.is_null(request.POST.get("status", ''))):
            input_error['status'] = 'Status is required'
            input_error['error'] = True
        return input_error['error']

    def request_to_form(self, request):
        self.form['id'] = int(request.POST.get('id', 0))
        self.form['attendance_id'] = request.POST.get('attendance_id')
        self.form['employee_id'] = request.POST.get('employee_id')
        self.form['date'] = request.POST.get('date')
        self.form['checkIn'] = request.POST.get('checkIn')
        self.form['status'] = request.POST.get('status')

    def form_to_model(self, obj):
        obj.id = self.form['id']
        obj.attendance_id = self.form['attendance_id']
        obj.employee_id = self.form['employee_id']
        obj.date = self.form['date']
        obj.checkIn = self.form['checkIn']
        obj.status = self.form['status']
        return obj

    def model_to_form(self, obj):
        self.form['id'] = obj.id
        self.form['attendance_id'] = obj.attendance_id
        self.form['employee_id'] = obj.employee_id
        self.form['date'] = obj.date
        self.form['checkIn'] = obj.checkIn
        self.form['status'] = obj.status

    def display(self, request, params = {}):
        return render(request, self.get_template(), {'form': self.form})

    def submit(self, request,params = {}):
            try:
                employee = self.form_to_model(Employee())
                self.get_service().save(employee)
                if self.form['id'] > 0:
                    self.form['message'] = 'Employee update Successfully...!!!'
                    self.form['error'] = False
                else:
                    self.form['message'] = 'Employee added successfully...!!!'
                    self.form['error'] = False

            except Exception as e:
                self.form['message'] = str(e)
                self.form['error'] = True

            return render(request,self.get_template(), {'form': self.form})

    def get_service(self):
        return EmployeeService()

    def get_template(self):
        return 'employee.html'