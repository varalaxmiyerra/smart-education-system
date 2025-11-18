from django.shortcuts import render, redirect
from django.contrib import messages
from admin_panel.models import Student, Course, Material, Video, Notification, Attendance, Contact

# Create your views here.
def dashboard_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    context = {
        'student': student,
    }
    return render(request, 'student/dashboard.html', context)

def live_sessions_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    context = {
        'student': student,
    }
    return render(request, 'student/live_sessions.html', context)

def courses_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    # Get courses for this student
    courses = student.enrolled_courses.all()
    
    context = {
        'student': student,
        'courses': courses,
    }
    return render(request, 'student/courses.html', context)

def analytics_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    context = {
        'student': student,
    }
    return render(request, 'student/analytics.html', context)

def materials_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    # Get materials for student's courses
    materials = Material.objects.filter(related_course__in=student.enrolled_courses.all(), approved=True)
    
    context = {
        'student': student,
        'materials': materials,
    }
    return render(request, 'student/materials.html', context)

def videos_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    # Get videos for student's courses
    videos = Video.objects.filter(course__in=student.enrolled_courses.all())
    
    context = {
        'student': student,
        'videos': videos,
    }
    return render(request, 'student/videos.html', context)

def about_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    context = {
        'student': student,
    }
    return render(request, 'student/about.html', context)

def contact_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    if request.method == 'POST':
        # Handle form submission
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        if name and email and subject and message:
            # Create a new contact message
            Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('student_panel:contact')
        else:
            messages.error(request, 'Please fill in all fields.')
    
    context = {
        'student': student,
    }
    return render(request, 'student/contact.html', context)

def assignments_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    context = {
        'student': student,
    }
    return render(request, 'student/assignments.html', context)

def notifications_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    # Get notifications for this student
    notifications = Notification.objects.filter(recipient_group='students') | Notification.objects.filter(recipient_group='all')
    
    context = {
        'student': student,
        'notifications': notifications,
    }
    return render(request, 'student/notifications.html', context)


def attendance_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    # Get attendance records for this student
    attendance_records = Attendance.objects.filter(user_type='student', user_id=student.student_id).order_by('-date')
    
    context = {
        'student': student,
        'attendance_records': attendance_records,
    }
    
    return render(request, 'student/attendance.html', context)

def system_settings_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    context = {
        'student': student,
    }
    return render(request, 'student/system_settings.html', context)

def profile_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    context = {
        'student': student,
    }
    return render(request, 'student/profile.html', context)

def search_results_view(request):
    # Check if student is logged in
    if 'student_id' not in request.session or request.session.get('user_type') != 'student':
        messages.error(request, 'You must be logged in as a student to access this page.')
        return redirect('accounts:login')
    
    # Get student information
    try:
        student = Student.objects.get(student_id=request.session['student_id'])
    except Student.DoesNotExist:
        messages.error(request, 'Student not found.')
        return redirect('accounts:login')
    
    query = request.GET.get('q', '')
    results = {}
    
    if query:
        # Search in student's courses
        course_results = Course.objects.filter(
            name__icontains=query,
            id__in=student.enrolled_courses.values_list('id', flat=True)
        ) | Course.objects.filter(
            description__icontains=query,
            id__in=student.enrolled_courses.values_list('id', flat=True)
        )
        
        # Search in materials for student's courses
        material_results = Material.objects.filter(
            title__icontains=query,
            related_course__in=student.enrolled_courses.all(),
            approved=True
        )
        
        # Search in videos for student's courses
        video_results = Video.objects.filter(
            title__icontains=query,
            course__in=student.enrolled_courses.all()
        )
        
        results = {
            'courses': course_results,
            'materials': material_results,
            'videos': video_results,
            'query': query
        }
    
    context = {
        'student': student,
        'results': results
    }
    return render(request, 'student/search_results.html', context)