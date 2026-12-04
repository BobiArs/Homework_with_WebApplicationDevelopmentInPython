from django.shortcuts import get_object_or_404, render
from rest_framework import generics
from .models import Student, Teacher, Department, Course, Enrollment
from .serializers import StudentSerializer, TeacherSerializer, DepartmentSerializer, \
    CourseSerializer, EnrollmentSerializer

def api_home(request):
    return render(request, 'academb/index.html')

# ДЛЯ СТУДЕНТІВ
class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all().order_by('id')
    serializer_class = StudentSerializer
    search_fields = ['first_name', 'last_name', 'email']

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

class StudentCoursesListView(generics.ListAPIView):
    serializer_class = CourseSerializer

    def get_queryset(self):
        student = get_object_or_404(Student, pk=self.kwargs['pk'])
        return student.courses.select_related('department', 'teacher').all()

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

# ДЛЯ ВЧИТЕЛІВ
class TeacherListCreateView(generics.ListCreateAPIView):
    queryset = Teacher.objects.select_related('department').all().order_by('id')
    serializer_class = TeacherSerializer
    filterset_fields = ['department', 'specialization']
    search_fields = ['first_name', 'last_name', 'email', 'specialization']

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

class TeacherDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Teacher.objects.select_related('department').all()
    serializer_class = TeacherSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

class TeacherCoursesListView(generics.ListAPIView):
    serializer_class = CourseSerializer

    def get_queryset(self):
        teacher = get_object_or_404(Teacher, pk=self.kwargs['pk'])
        return teacher.courses.select_related('department', 'teacher').all()

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

# ДЛЯ КАФЕДР
class DepartmentListCreateView(generics.ListCreateAPIView):
    queryset = Department.objects.all().order_by('id')
    serializer_class = DepartmentSerializer
    search_fields = ['name', 'building']

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

class DepartmentTeachersListView(generics.ListAPIView):
    serializer_class = TeacherSerializer

    def get_queryset(self):
        department = get_object_or_404(Department, pk=self.kwargs['pk'])
        return department.teachers.select_related('department').all()

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

# ДЛЯ КУРСІВ
class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.select_related('teacher', 'department').all().order_by('id')
    serializer_class = CourseSerializer
    filterset_fields = ['department']
    search_fields = ['name']

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.select_related('teacher', 'department').all()
    serializer_class = CourseSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

class CourseStudentsListView(generics.ListAPIView):
    serializer_class = StudentSerializer

    def get_queryset(self):
        course = get_object_or_404(Course, pk=self.kwargs['pk'])
        return course.students.all()

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

# І ДЛЯ ЗАПИСІВ НА КУРСИ + УСПІШНІСТЬ
class EnrollmentListCreateView(generics.ListCreateAPIView):
    queryset = Enrollment.objects.select_related('student', 'course').all().order_by('id')
    serializer_class = EnrollmentSerializer
    filterset_fields = ['student', 'course', 'status']

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

class EnrollmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Enrollment.objects.select_related('student', 'course').all()
    serializer_class = EnrollmentSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)