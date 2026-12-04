from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from .models import Student, Teacher, Course, Department, Enrollment

# class CourseShortSerializer(serializers.ModelSerializer):
#     department_name = serializers.CharField(source='department.name', read_only=True)
#     teacher_name = serializers.SerializerMethodField()
#
#     class Meta:
#         model = Course
#         fields = ['id', 'name', 'credits', 'department_name', 'teacher_name']
#
#     def get_teacher_name(self, obj):
#         if obj.teacher:
#             return f"{obj.teacher.first_name} {obj.teacher.last_name}"
#
#         return None
#
# class StudentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Student
#         fields = [
#             'id',
#             'first_name',
#             'last_name',
#             'email',
#             'date_of_birth',
#             'enrollment_date',
#         ]
#
# class TeacherSerializer(serializers.ModelSerializer):
#     department_name = serializers.CharField(source='department.name', read_only=True)
#
#     class Meta:
#         model = Teacher
#         fields = [
#             'id',
#             'first_name',
#             'last_name',
#             'email',
#             'specialization',
#             'experience',
#             'department',
#             'department_name',
#         ]
#
# class DepartmentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Department
#         fields = ['id', 'name', 'description', 'building']
#
# class CourseSerializer(serializers.ModelSerializer):
#     department_name = serializers.CharField(source='department.name', read_only=True)
#     teacher_name = serializers.SerializerMethodField()
#
#     class Meta:
#         model = Course
#         fields = [
#             'id',
#             'name',
#             'description',
#             'credits',
#             'teacher',
#             'teacher_name',
#             'department',
#             'department_name',
#         ]
#
#     def get_teacher_name(self, obj):
#         if obj.teacher:
#             return f"{obj.teacher.first_name} {obj.teacher.last_name}"
#
#         return None
#
# class EnrollmentSerializer(serializers.ModelSerializer):
#     student_name = serializers.SerializerMethodField()
#     course_name = serializers.CharField(source='course.name', read_only=True)
#
#     class Meta:
#         model = Enrollment
#         fields = [
#             'id',
#             'student',
#             'student_name',
#             'course',
#             'course_name',
#             'enrollment_date',
#             'grade',
#             'status',
#         ]
#         read_only_fields = ['enrollment_date']
#         validators = [
#             UniqueTogetherValidator(
#                 queryset=Enrollment.objects.all(),
#                 fields=['student', 'course'],
#                 message="Цей студент уже записаний на вказаний курс."
#             )
#         ]
#
#     def get_student_name(self, obj):
#         return f"{obj.student.first_name} {obj.student.last_name}"

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'