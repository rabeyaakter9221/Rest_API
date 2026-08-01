from django.shortcuts import render,redirect
from django.http import HttpResponse
from myAPIapp.serializer import *
from myAPIapp.models import *
from django.http import JsonResponse
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def studentList(request):
    if request.method=="GET":
        students=studentModel.objects.all()
        serializer=studentSerilizers(students, many=True)
        return JsonResponse(serializer.data, safe=False)
    elif request.method=="POST":
        data= JSONParser().parse(request)
        serializer = studentSerilizers(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
    return JsonResponse (serializer.data, status=400)
    

@csrf_exempt
def studentdetails(request,id):
    student=studentModel.objects.get(id=id)
    if request.method=="GET":
        serializer=studentSerilizers(student)
        return JsonResponse(serializer.data)
    if request.method=="PUT":
        data=JSONParser().parse(request)
        serializer=studentSerilizers(student, data=data)
        if serializer.is_valid():
            serializer.save()

            return JsonResponse(serializer.data)
    elif request.method == "DELETE":
        student.delete()
        return HttpResponse(status=204)

@csrf_exempt   
def teacherlist(request):
    if request.method=="GET":
        teachers=teacherModel.objects.all()
        serializer=teacherSerilizers(teachers, many=True)
        return JsonResponse(serializer.data, safe=False)
    elif request.method=="POST":
        data= JSONParser().parse(request)
        serializer = teacherSerilizers(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
    return JsonResponse (serializer.data, status=400)

@csrf_exempt
def teacheredit(request,id):
    teachers=teacherModel.objects.get(id=id)
    if request.method=="GET":
        serializer=teacherSerilizers(teachers)
        return JsonResponse(serializer.data)
    if request.method=="PUT":
        data=JSONParser().parse(request)
        serializer=teacherSerilizers(teachers, data=data)
        if serializer.is_valid():
            serializer.save()

            return JsonResponse(serializer.data)
    elif request.method == "DELETE":
        teachers.delete()
        return HttpResponse(status=204)


@csrf_exempt   
def teacherlist(request):
    if request.method=="GET":
        teachers=teacherModel.objects.all()
        serializer=teacherSerilizers(teachers, many=True)
        return JsonResponse(serializer.data, safe=False)
    elif request.method=="POST":
        data= JSONParser().parse(request)
        serializer = teacherSerilizers(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
    return JsonResponse (serializer.data, status=400)

@csrf_exempt
def teacheredit(request,id):
    teachers=teacherModel.objects.get(id=id)
    if request.method=="GET":
        serializer=teacherSerilizers(teachers)
        return JsonResponse(serializer.data)
    if request.method=="PUT":
        data=JSONParser().parse(request)
        serializer=teacherSerilizers(teachers, data=data)
        if serializer.is_valid():
            serializer.save()

            return JsonResponse(serializer.data)
    elif request.method == "DELETE":
        teachers.delete()
        return HttpResponse(status=204)


@csrf_exempt   
def teacherlist(request):
    if request.method=="GET":
        teachers=teacherModel.objects.all()
        serializer=teacherSerilizers(teachers, many=True)
        return JsonResponse(serializer.data, safe=False)
    elif request.method=="POST":
        data= JSONParser().parse(request)
        serializer = teacherSerilizers(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
    return JsonResponse (serializer.data, status=400)

@csrf_exempt
def teacheredit(request,id):
    teachers=teacherModel.objects.get(id=id)
    if request.method=="GET":
        serializer=teacherSerilizers(teachers)
        return JsonResponse(serializer.data)
    if request.method=="PUT":
        data=JSONParser().parse(request)
        serializer=teacherSerilizers(teachers, data=data)
        if serializer.is_valid():
            serializer.save()

            return JsonResponse(serializer.data)
    elif request.method == "DELETE":
        teachers.delete()
        return HttpResponse(status=204)



@csrf_exempt   
def teacherlist(request):
    if request.method=="GET":
        teachers=teacherModel.objects.all()
        serializer=teacherSerilizers(teachers, many=True)
        return JsonResponse(serializer.data, safe=False)
    elif request.method=="POST":
        data= JSONParser().parse(request)
        serializer = teacherSerilizers(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
    return JsonResponse (serializer.data, status=400)

@csrf_exempt
def teacheredit(request,id):
    teachers=teacherModel.objects.get(id=id)
    if request.method=="GET":
        serializer=teacherSerilizers(teachers)
        return JsonResponse(serializer.data)
    if request.method=="PUT":
        data=JSONParser().parse(request)
        serializer=teacherSerilizers(teachers, data=data)
        if serializer.is_valid():
            serializer.save()

            return JsonResponse(serializer.data)
    elif request.method == "DELETE":
        teachers.delete()
        return HttpResponse(status=204)
    
@csrf_exempt   
def employelist(request):
    if request.method=="GET":
        employes=employeModel.objects.all()
        serializer=employeSerilizers(employes, many=True)
        return JsonResponse(serializer.data, safe=False)
    elif request.method=="POST":
        data= JSONParser().parse(request)
        serializer = employeSerilizers(data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data,status=201)
    return JsonResponse (serializer.data, status=400)

@csrf_exempt
def employeedit(request,id):
    employes=employeModel.objects.get(id=id)
    if request.method=="GET":
        serializer=employeSerilizers(employes)
        return JsonResponse(serializer.data)
    if request.method=="PUT":
        data=JSONParser().parse(request)
        serializer=employeSerilizers(employes, data=data)
        if serializer.is_valid():
            serializer.save()
            return JsonResponse(serializer.data)
    elif request.method == "DELETE":
        employes.delete()
        return HttpResponse(status=204)





# Create your views here.
