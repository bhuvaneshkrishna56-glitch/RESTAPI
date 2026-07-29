from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Student
from .serializers import StudentSerializer


@api_view(["GET", "POST"])
def student_list(request):
    if request.method == "GET":
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response({"message": "Student list retrieved successfully", "data": serializer.data}, status=status.HTTP_200_OK)

    if request.method == "POST":
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Student created successfully", "data": serializer.data}, status=status.HTTP_201_CREATED)
        else:
            return Response({"message": "Student could not be created", "errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def student_detail(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    if request.method in ["PUT", "PATCH"]:
        serializer = StudentSerializer(student, data=request.data, partial=request.method == "PATCH")

        if serializer.is_valid():
            serializer.save()
            return Response({"message": f"Student updated successfully {pk}", "data": serializer.data}, status=status.HTTP_200_OK)
        else:
            return Response({"message": "Student could not be updated", "errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        

        

    if request.method == "DELETE":
        student.delete()

        if not Student.objects.filter(pk=pk).exists():
            return Response(
                {"message": f"Student deleted successfully {pk}"},
                status=status.HTTP_200_OK,
            )

        return Response(
            {"message": "Student could not be deleted"},
            status=status.HTTP_400_BAD_REQUEST,
        )

