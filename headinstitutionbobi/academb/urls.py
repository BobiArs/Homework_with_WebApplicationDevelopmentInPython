from django.urls import path
from .views import (
    StudentListCreateView,
    StudentDetailView,
    StudentCoursesListView,
    TeacherListCreateView,
    TeacherDetailView, DepartmentListCreateView, DepartmentDetailView, DepartmentTeachersListView, CourseListCreateView,
    CourseDetailView, CourseStudentsListView, EnrollmentListCreateView, EnrollmentDetailView,
)

urlpatterns = [
    # Студенти
    path('students/', StudentListCreateView.as_view(), name='student-list-create'),
    path('students/<int:pk>/', StudentDetailView.as_view(), name='student-detail'),
    path('students/<int:pk>/courses/', StudentCoursesListView.as_view(), name='student-courses'),

    # Викладачі
    path('teachers/', TeacherListCreateView.as_view(), name='teacher-list-create'),
    path('teachers/<int:pk>/', TeacherDetailView.as_view(), name='teacher-detail'),

    # Кафедри
    path('departments/', DepartmentListCreateView.as_view(), name='department-list-create'),
    path('departments/<int:pk>/', DepartmentDetailView.as_view(), name='department-detail'),
    path('departments/<int:pk>/teachers/', DepartmentTeachersListView.as_view(), name='department-teachers'),

    # Курси
    path('courses/', CourseListCreateView.as_view(), name='course-list-create'),
    path('courses/<int:pk>/', CourseDetailView.as_view(), name='course-detail'),
    path('courses/<int:pk>/students/', CourseStudentsListView.as_view(), name='course-students'),

    # І записи на курси + успішність
    path('enrollments/', EnrollmentListCreateView.as_view(), name='enrollment-list-create'),
    path('enrollments/<int:pk>/', EnrollmentDetailView.as_view(), name='enrollment-detail'),
]