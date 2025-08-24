from django.shortcuts import render
from rest_framework import generics, status
from .models import Students
from .serializers import StudentsSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

class StudentsListApiView(APIView):
    def get(self,request):
        students = Students.objects.all()
        serializer_data = StudentsSerializer(students,many=True).data
        info = {
            'status':'Studentlar Ro`yxati!',
            'students list':serializer_data
        }
        return Response(info, status=status.HTTP_200_OK)

class StudentListCreateApiView(APIView):
    def post(self,request):
        dataX = request.data
        serializer = StudentsSerializer(data=dataX)
        if serializer.is_valid():
            serializer.save()
            info = {
                'status' : 'it saved in Database',
                'product' : dataX
            }
            return Response(info)

class StudentsDetailApiView(APIView):
    def get(self,request,pk):
        students = Students.objects.get(id=pk)
        serializer_data = StudentsSerializer(students)
        info = {
            'status' : 'All about this product is here!',
            'products' : serializer_data
        }
        return Response(info)

class StudentsDeleteApiView(APIView):
    def delete(self,request,pk):
        try:
            students = Students.objects.get(id=pk)
            students.delete()
            return Response({'status : This product deleted successfully!'}, status=status.HTTP_200_OK)
        except:
            return Response({'Cannot find something like this!'}, status=status.HTTP_400_BAD_REQUEST)


class StudentsUpdateApiView(APIView):
    def put(self,request,pk):
        student=get_object_or_404(Students,pk=pk)
        serializer = StudentsSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def patch(self,request,pk):
        try:
            student = Students.objects.get(id=pk)
            serializer = StudentsSerializer(student,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        except:
            return Response({"There is error in your serializer"})


class StudentsCreateApiView(APIView):
    def post(self, request):
        dataX = request.data
        serializer = StudentsSerializer(data=dataX)
        if serializer.is_valid():
            serializer.save()
            info = {
                'status' : 'This student is saved to Database',
                'student info' : dataX
            }
            return Response(info)


class StudentsMixedApiView(APIView):
    def get(self,request,pk):
        student = get_object_or_404(Students,pk=pk)
        serializer_data = StudentsSerializer(student).data
        info = {
            'status' : 'About this book',
            'student':serializer_data
        }
        return Response(info)
    def delete(self,request,pk):
        try:
            student=Students.objects.get(id=pk)
            student.delete()
            return Response({'status' : 'This student delete!'})
        except:
            return Response({'status' : "There isn't student like that!"})
    def put(self,request,pk):
        student=get_object_or_404(Students,pk=pk)
        serializer = StudentsSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def patch(self,request,pk):
        student = get_object_or_404(Students, pk=pk)
        serializer = StudentsSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)