
from django.contrib import admin
from django.urls import path
from myAPIapp.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', studentList),
    path('teacherlist/', teacherlist),
    path('employelist/', employelist),
    path('studentdetails/<int:id>/', studentdetails),
    path('teacherE/<int:id>/', teacheredit ),
    path('employeedit/<int:id>/', employeedit),
]
