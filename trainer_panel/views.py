from django.shortcuts import render, redirect
from django.contrib import messages
from admin_panel.models import Trainer, Student, Course, Material, Video, Notification, Contact, Attendance
from datetime import date

# Create your views here.
def dashboard_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    context = {
        'trainer': trainer,
    }
    return render(request, 'trainer/dashboard.html', context)

def student_page_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    # Get students for this trainer's courses
    students = Student.objects.filter(enrolled_courses__trainer=trainer).distinct()
    
    context = {
        'trainer': trainer,
        'students': students,
    }
    return render(request, 'trainer/student_page.html', context)

def live_sessions_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    context = {
        'trainer': trainer,
    }
    return render(request, 'trainer/live_sessions.html', context)

def courses_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    # Get courses for this trainer
    courses = Course.objects.filter(trainer=trainer)
    
    context = {
        'trainer': trainer,
        'courses': courses,
    }
    return render(request, 'trainer/courses.html', context)

def analytics_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    context = {
        'trainer': trainer,
    }
    return render(request, 'trainer/analytics.html', context)

def materials_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    # Get materials for this trainer's courses
    materials = Material.objects.filter(related_course__trainer=trainer)
    
    context = {
        'trainer': trainer,
        'materials': materials,
    }
    return render(request, 'trainer/materials.html', context)

def videos_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    # Get videos for this trainer's courses
    videos = Video.objects.filter(course__trainer=trainer)
    
    context = {
        'trainer': trainer,
        'videos': videos,
    }
    return render(request, 'trainer/videos.html', context)

def about_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    context = {
        'trainer': trainer,
    }
    return render(request, 'trainer/about.html', context)

def contact_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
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
            return redirect('trainer_panel:contact')
        else:
            messages.error(request, 'Please fill in all fields.')
    
    context = {
        'trainer': trainer,
    }
    return render(request, 'trainer/contact.html', context)

def assignments_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    context = {
        'trainer': trainer,
    }
    return render(request, 'trainer/assignments.html', context)


def attendance_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    # Get today's date
    today = date.today()
    
    # Get courses taught by this trainer
    courses = Course.objects.filter(trainer=trainer)
    
    # Get students enrolled in this trainer's courses
    students = Student.objects.filter(enrolled_courses__trainer=trainer).distinct()
    
    # Get attendance records for today
    today_attendance = Attendance.objects.filter(date=today, user_type='student', course__trainer=trainer)
    
    if request.method == 'POST':
        # Handle attendance marking
        date_str = request.POST.get('date', str(today))
        selected_date = date.fromisoformat(date_str) if date_str else today
        
        # Process student attendance
        for student in students:
            status_key = f"student_{student.student_id}"
            course_key = f"course_{student.student_id}"
            
            if status_key in request.POST:
                status = request.POST.get(status_key)
                course_id = request.POST.get(course_key)
                
                # Get course if provided
                course = None
                if course_id:
                    try:
                        course = Course.objects.get(id=course_id, trainer=trainer)
                    except Course.DoesNotExist:
                        pass
                
                # Create or update attendance record
                Attendance.objects.update_or_create(
                    user_type='student',
                    user_id=student.student_id,
                    date=selected_date,
                    course=course,
                    defaults={
                        'user_name': student.name,
                        'status': status,
                    }
                )
        
        messages.success(request, f'Attendance for {selected_date} updated successfully!')
        return redirect('trainer_panel:attendance')
    
    # Prepare context data
    # Group attendance by student ID for easier template rendering
    student_attendance = {}
    for record in today_attendance:
        student_attendance[record.user_id] = record
    
    # Prepare student-specific courses mapping
    student_courses = {}
    for student in students:
        student_courses[student.student_id] = student.enrolled_courses.filter(trainer=trainer)
    
    context = {
        'trainer': trainer,
        'students': students,
        'courses': courses,
        'today': today,
        'student_attendance': student_attendance,
        'student_courses': student_courses,
    }
    
    return render(request, 'trainer/attendance.html', context)

def notifications_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    # Get notifications for this trainer
    notifications = Notification.objects.filter(recipient_group='trainers') | Notification.objects.filter(recipient_group='all')
    
    context = {
        'trainer': trainer,
        'notifications': notifications,
    }
    return render(request, 'trainer/notifications.html', context)

def system_settings_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    context = {
        'trainer': trainer,
    }
    return render(request, 'trainer/system_settings.html', context)

def profile_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    context = {
        'trainer': trainer,
    }
    return render(request, 'trainer/profile.html', context)

def search_results_view(request):
    # Check if trainer is logged in
    if 'trainer_id' not in request.session or request.session.get('user_type') != 'trainer':
        messages.error(request, 'You must be logged in as a trainer to access this page.')
        return redirect('accounts:login')
    
    # Get trainer information
    try:
        trainer = Trainer.objects.get(trainer_id=request.session['trainer_id'])
    except Trainer.DoesNotExist:
        messages.error(request, 'Trainer not found.')
        return redirect('accounts:login')
    
    query = request.GET.get('q', '')
    results = {}
    
    if query:
        # Search in students enrolled in trainer's courses
        student_results = Student.objects.filter(
            name__icontains=query,
            enrolled_courses__trainer=trainer
        ).distinct()
        
        # Search in trainer's courses
        course_results = Course.objects.filter(
            name__icontains=query,
            trainer=trainer
        ) | Course.objects.filter(
            description__icontains=query,
            trainer=trainer
        )
        
        # Search in materials for trainer's courses
        material_results = Material.objects.filter(
            title__icontains=query,
            related_course__trainer=trainer
        )
        
        # Search in videos for trainer's courses
        video_results = Video.objects.filter(
            title__icontains=query,
            course__trainer=trainer
        )
        
        results = {
            'students': student_results,
            'courses': course_results,
            'materials': material_results,
            'videos': video_results,
            'query': query
        }
    
    context = {
        'trainer': trainer,
        'results': results
    }
    return render(request, 'trainer/search_results.html', context)
