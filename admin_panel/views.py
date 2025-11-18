from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Trainer, Student, Course, Material, Video, Notification, Contact, Attendance
from django.db.models import Count
import json
from datetime import date, datetime

# Create your views here.
@login_required
def dashboard_view(request):
    # Get statistics
    total_trainers = Trainer.objects.count()
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    total_materials = Material.objects.count()
    
    # Get recent notifications
    recent_notifications = Notification.objects.order_by('-date')[:5]
    
    context = {
        'total_trainers': total_trainers,
        'total_students': total_students,
        'total_courses': total_courses,
        'total_materials': total_materials,
        'recent_notifications': recent_notifications,
    }
    return render(request, 'admin/dashboard.html', context)

@login_required
def trainer_page_view(request):
    trainers = Trainer.objects.all()
    if request.method == 'POST':
        # Handle form submission for adding/editing trainer
        trainer_id = request.POST.get('trainer_id')
        password = request.POST.get('password')
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        experience = request.POST.get('experience')
        
        if trainer_id and password and name and email and subject:
            # Check if trainer_id already exists
            if Trainer.objects.filter(trainer_id=trainer_id).exists():
                messages.error(request, 'Trainer ID already exists!')
            else:
                Trainer.objects.create(
                    trainer_id=trainer_id,
                    password=password,
                    name=name,
                    email=email,
                    subject=subject,
                    experience=experience
                )
                messages.success(request, 'Trainer added successfully!')
                return redirect('admin_panel:trainer_page')
        else:
            messages.error(request, 'Please fill in all required fields!')
    
    context = {
        'trainers': trainers,
    }
    return render(request, 'admin/trainer.html', context)

@login_required
def student_page_view(request):
    students = Student.objects.all()
    courses = Course.objects.all()
    
    if request.method == 'POST':
        # Handle form submission for adding/editing student
        student_id = request.POST.get('student_id')
        password = request.POST.get('password')
        name = request.POST.get('name')
        email = request.POST.get('email')
        course_ids = request.POST.getlist('courses')
        
        if student_id and password and name and email:
            # Check if student_id already exists
            if Student.objects.filter(student_id=student_id).exists():
                messages.error(request, 'Student ID already exists!')
            else:
                student = Student.objects.create(
                    student_id=student_id,
                    password=password,
                    name=name,
                    email=email
                )
                # Add courses to student
                for course_id in course_ids:
                    course = Course.objects.get(id=course_id)
                    student.enrolled_courses.add(course)
                
                messages.success(request, 'Student added successfully!')
                return redirect('admin_panel:student_page')
        else:
            messages.error(request, 'Please fill in all required fields!')
    
    context = {
        'students': students,
        'courses': courses,
    }
    return render(request, 'admin/student.html', context)

@login_required
def course_view(request):
    courses = Course.objects.all()
    trainers = Trainer.objects.all()
    
    if request.method == 'POST':
        # Handle form submission for adding/editing course
        name = request.POST.get('name')
        description = request.POST.get('description')
        trainer_id = request.POST.get('trainer')
        image_url = request.POST.get('image_url', '')
        
        if name and description and trainer_id:
            trainer = Trainer.objects.get(id=trainer_id)
            Course.objects.create(
                name=name,
                description=description,
                trainer=trainer,
                image_url=image_url if image_url else None
            )
            messages.success(request, 'Course added successfully!')
            return redirect('admin_panel:courses')
    
    context = {
        'courses': courses,
        'trainers': trainers,
    }
    return render(request, 'admin/course.html', context)

@login_required
def analytics_view(request):
    # Get data for charts
    # For simplicity, we'll create some sample data
    # In a real application, you would query your database for this data
    
    # Users over time (sample data)
    users_data = [
        {'month': 'Jan', 'users': 10},
        {'month': 'Feb', 'users': 15},
        {'month': 'Mar', 'users': 20},
        {'month': 'Apr', 'users': 25},
        {'month': 'May', 'users': 30},
        {'month': 'Jun', 'users': 35},
    ]
    
    # Courses growth (sample data)
    courses_data = [
        {'month': 'Jan', 'courses': 5},
        {'month': 'Feb', 'courses': 7},
        {'month': 'Mar', 'courses': 10},
        {'month': 'Apr', 'courses': 12},
        {'month': 'May', 'courses': 15},
        {'month': 'Jun', 'courses': 18},
    ]
    
    context = {
        'users_data': json.dumps(users_data),
        'courses_data': json.dumps(courses_data),
    }
    return render(request, 'admin/analytics.html', context)

@login_required
def materials_view(request):
    materials = Material.objects.all()
    courses = Course.objects.all()  # Get all courses for the dropdown
    
    if request.method == 'POST':
        # Handle form submission for adding material
        if 'approve_material' in request.POST:
            # Handle material approval
            material_id = request.POST.get('approve_material')
            try:
                material = Material.objects.get(id=material_id)
                material.approved = True
                material.save()
                messages.success(request, f'Material "{material.title}" approved successfully!')
            except Material.DoesNotExist:
                messages.error(request, 'Material not found!')
            return redirect('admin_panel:materials')
        elif 'title' in request.POST:
            # Handle new material upload
            title = request.POST.get('title')
            file = request.FILES.get('file')
            related_course_id = request.POST.get('related_course')
            
            if title and file and related_course_id:
                try:
                    related_course = Course.objects.get(id=related_course_id)
                    Material.objects.create(
                        title=title,
                        file=file,
                        related_course=related_course
                    )
                    messages.success(request, 'Material uploaded successfully!')
                except Course.DoesNotExist:
                    messages.error(request, 'Invalid course selected!')
            else:
                messages.error(request, 'Please fill in all required fields!')
            
            return redirect('admin_panel:materials')
    
    context = {
        'materials': materials,
        'courses': courses,  # Pass courses to the template
    }
    return render(request, 'admin/materials.html', context)

@login_required
def videos_view(request):
    videos = Video.objects.all()
    courses = Course.objects.all()  # Get all courses for the dropdown
    
    if request.method == 'POST':
        # Handle form submission for adding video
        title = request.POST.get('title')
        video_link = request.POST.get('video_link')
        course_id = request.POST.get('course')
        
        if title and video_link and course_id:
            try:
                course = Course.objects.get(id=course_id)
                Video.objects.create(
                    title=title,
                    video_link=video_link,
                    course=course
                )
                messages.success(request, 'Video added successfully!')
            except Course.DoesNotExist:
                messages.error(request, 'Invalid course selected!')
        else:
            messages.error(request, 'Please fill in all required fields!')
        
        return redirect('admin_panel:videos')
    
    context = {
        'videos': videos,
        'courses': courses,  # Pass courses to the template
    }
    return render(request, 'admin/videos.html', context)

@login_required
def about_view(request):
    return render(request, 'admin/about.html')

@login_required
def contact_info_view(request):
    contacts = Contact.objects.all().order_by('-created_at')
    context = {
        'contacts': contacts,
    }
    return render(request, 'admin/contact.html', context)

@login_required
def notifications_view(request):
    notifications = Notification.objects.all().order_by('-date')
    
    if request.method == 'POST':
        # Handle form submission for adding notification
        message = request.POST.get('message')
        recipient_group = request.POST.get('recipient_group')
        
        if message and recipient_group:
            Notification.objects.create(
                message=message,
                recipient_group=recipient_group
            )
            messages.success(request, 'Notification sent successfully!')
            return redirect('admin_panel:notifications')
    
    context = {
        'notifications': notifications,
    }
    return render(request, 'admin/notifications.html', context)

@login_required
def system_settings_view(request):
    # Initialize default settings if not in session
    if 'site_settings' not in request.session:
        request.session['site_settings'] = {
            'username': 'admin',
            'email': 'admin@example.com',
            'first_name': 'Admin',
            'last_name': 'User',
            'site_name': 'Smart Education System',
            'site_description': 'An innovative learning management system for modern education.',
            'theme': 'light'
        }
    
    if request.method == 'POST':
        # Handle form submission for system settings
        # Profile settings
        username = request.POST.get('username', 'admin')
        email = request.POST.get('email', 'admin@example.com')
        first_name = request.POST.get('first_name', 'Admin')
        last_name = request.POST.get('last_name', 'User')
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        
        # Site configuration
        site_name = request.POST.get('site_name', 'Smart Education System')
        site_description = request.POST.get('site_description', 'An innovative learning management system for modern education.')
        theme = request.POST.get('theme', 'light')
        
        # Update session with new settings
        request.session['site_settings'] = {
            'username': username,
            'email': email,
            'first_name': first_name,
            'last_name': last_name,
            'site_name': site_name,
            'site_description': site_description,
            'theme': theme
        }
        
        # Handle password change
        if current_password and new_password:
            # Verify current password
            if request.user.check_password(current_password):
                # Set new password
                request.user.set_password(new_password)
                request.user.save()
                messages.success(request, 'Settings and password saved successfully!')
                # Important: Re-authenticate the user after password change
                from django.contrib.auth import update_session_auth_hash
                update_session_auth_hash(request, request.user)
            else:
                messages.error(request, 'Current password is incorrect.')
        else:
            messages.success(request, 'Settings saved successfully!')
        
        return redirect('admin_panel:system_settings')
    
    # Load settings from session
    site_settings = request.session.get('site_settings', {})
    
    return render(request, 'admin/settings.html', {'site_settings': site_settings})

@login_required
def profile_view(request):
    # Load settings from session
    site_settings = request.session.get('site_settings', {})
    
    context = {
        'site_settings': site_settings,
    }
    return render(request, 'admin/profile.html', context)

# Additional views for editing/deleting records
@login_required
def edit_trainer(request, trainer_id):
    trainer = Trainer.objects.get(id=trainer_id)
    
    if request.method == 'POST':
        trainer.trainer_id = request.POST.get('trainer_id')
        trainer.password = request.POST.get('password')
        trainer.name = request.POST.get('name')
        trainer.email = request.POST.get('email')
        trainer.subject = request.POST.get('subject')
        trainer.experience = request.POST.get('experience')
        trainer.save()
        
        messages.success(request, 'Trainer updated successfully!')
        return redirect('admin_panel:trainer_page')
    
    context = {
        'trainer': trainer,
    }
    return render(request, 'admin/edit_trainer.html', context)

@login_required
def delete_trainer(request, trainer_id):
    trainer = Trainer.objects.get(id=trainer_id)
    trainer.delete()
    messages.success(request, 'Trainer deleted successfully!')
    return redirect('admin_panel:trainer_page')

@login_required
def edit_student(request, student_id):
    student = Student.objects.get(id=student_id)
    courses = Course.objects.all()
    
    if request.method == 'POST':
        student.student_id = request.POST.get('student_id')
        student.password = request.POST.get('password')
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        course_ids = request.POST.getlist('courses')
        
        student.save()
        
        # Update courses
        student.enrolled_courses.clear()
        for course_id in course_ids:
            course = Course.objects.get(id=course_id)
            student.enrolled_courses.add(course)
        
        messages.success(request, 'Student updated successfully!')
        return redirect('admin_panel:student_page')
    
    context = {
        'student': student,
        'courses': courses,
    }
    return render(request, 'admin/edit_student.html', context)

@login_required
def delete_student(request, student_id):
    student = Student.objects.get(id=student_id)
    student.delete()
    messages.success(request, 'Student deleted successfully!')
    return redirect('admin_panel:student_page')

@login_required
def edit_course(request, course_id):
    course = Course.objects.get(id=course_id)
    trainers = Trainer.objects.all()
    
    if request.method == 'POST':
        course.name = request.POST.get('name')
        course.description = request.POST.get('description')
        trainer_id = request.POST.get('trainer')
        image_url = request.POST.get('image_url', '')
        
        course.trainer = Trainer.objects.get(id=trainer_id)
        course.image_url = image_url if image_url else None
        course.save()
        
        messages.success(request, 'Course updated successfully!')
        return redirect('admin_panel:courses')
    
    context = {
        'course': course,
        'trainers': trainers,
    }
    return render(request, 'admin/edit_course.html', context)

@login_required
def delete_course(request, course_id):
    course = Course.objects.get(id=course_id)
    course.delete()
    messages.success(request, 'Course deleted successfully!')
    return redirect('admin_panel:courses')

@login_required
def delete_contact(request, contact_id):
    contact = Contact.objects.get(id=contact_id)
    contact.delete()
    messages.success(request, 'Contact message deleted successfully!')
    return redirect('admin_panel:contact')

@login_required
def reply_contact(request, contact_id):
    contact = Contact.objects.get(id=contact_id)
    
    if request.method == 'POST':
        # In a real application, you would send an email here
        # For now, we'll just show a success message
        messages.success(request, f'Reply sent to {contact.name} successfully!')
        return redirect('admin_panel:contact')
    
    context = {
        'contact': contact,
    }
    return render(request, 'admin/reply_contact.html', context)

@login_required
def delete_notification(request, notification_id):
    notification = Notification.objects.get(id=notification_id)
    notification.delete()
    messages.success(request, 'Notification deleted successfully!')
    return redirect('admin_panel:notifications')

@login_required
def approve_material(request, material_id):
    material = Material.objects.get(id=material_id)
    material.approved = True
    material.save()
    messages.success(request, f'Material "{material.title}" approved successfully!')
    return redirect('admin_panel:materials')

@login_required
def contact_view(request):
    contacts = Contact.objects.all().order_by('-created_at')
    context = {
        'contacts': contacts,
    }
    return render(request, 'admin/contact.html', context)

@login_required
def search_results_view(request):
    query = request.GET.get('q', '')
    results = {}
    
    if query:
        # Search in different models
        trainer_results = Trainer.objects.filter(
            name__icontains=query
        ) | Trainer.objects.filter(
            subject__icontains=query
        )
        
        student_results = Student.objects.filter(
            name__icontains=query
        )
        
        course_results = Course.objects.filter(
            name__icontains=query
        ) | Course.objects.filter(
            description__icontains=query
        )
        
        material_results = Material.objects.filter(
            title__icontains=query
        )
        
        results = {
            'trainers': trainer_results,
            'students': student_results,
            'courses': course_results,
            'materials': material_results,
            'query': query
        }
    
    return render(request, 'admin/search_results.html', results)

@login_required
def attendance_view(request):
    """View to display and manage attendance"""
    # Get today's date
    today = date.today()
    
    # Get all students and trainers
    students = Student.objects.all()
    trainers = Trainer.objects.all()
    courses = Course.objects.all()
    
    # Get attendance records for today
    today_attendance = Attendance.objects.filter(date=today)
    
    if request.method == 'POST':
        # Handle attendance marking
        date_str = request.POST.get('date', str(today))
        selected_date = datetime.strptime(date_str, '%Y-%m-%d').date() if date_str else today
        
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
                        course = Course.objects.get(id=course_id)
                    except Course.DoesNotExist:
                        pass
                
                # Create or update attendance record
                Attendance.objects.update_or_create(
                    user_type='student',
                    user_id=student.student_id,
                    date=selected_date,
                    defaults={
                        'user_name': student.name,
                        'status': status,
                        'course': course,
                        'marked_by': request.user
                    }
                )
        
        # Process trainer attendance
        for trainer in trainers:
            status_key = f"trainer_{trainer.trainer_id}"
            
            if status_key in request.POST:
                status = request.POST.get(status_key)
                
                # Create or update attendance record
                Attendance.objects.update_or_create(
                    user_type='trainer',
                    user_id=trainer.trainer_id,
                    date=selected_date,
                    defaults={
                        'user_name': trainer.name,
                        'status': status,
                        'course': None,  # Trainers don't have specific courses for attendance
                        'marked_by': request.user
                    }
                )
        
        messages.success(request, f'Attendance for {selected_date} updated successfully!')
        return redirect('admin_panel:attendance')
    
    # Prepare context data
    # Group attendance by user type for easier template rendering
    student_attendance = {}
    trainer_attendance = {}
    
    for record in today_attendance:
        if record.user_type == 'student':
            student_attendance[record.user_id] = record
        elif record.user_type == 'trainer':
            trainer_attendance[record.user_id] = record
    
    # Prepare student-specific courses mapping
    student_courses = {}
    for student in students:
        student_courses[student.student_id] = student.enrolled_courses.all()
    
    context = {
        'students': students,
        'trainers': trainers,
        'courses': courses,
        'today': today,
        'student_attendance': student_attendance,
        'trainer_attendance': trainer_attendance,
        'student_courses': student_courses,
    }
    
    return render(request, 'admin/attendance.html', context)


@login_required
def attendance_report_view(request):
    """View to display attendance reports"""
    # Get filter parameters
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    user_type = request.GET.get('user_type', 'all')
    course_id = request.GET.get('course')
    
    # Set default dates (last 30 days)
    if not start_date:
        start_date = date.today().replace(day=1)  # First day of current month
    else:
        start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        
    if not end_date:
        end_date = date.today()
    else:
        end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
    
    # Filter attendance records
    attendance_records = Attendance.objects.filter(date__range=[start_date, end_date])
    
    if user_type != 'all':
        attendance_records = attendance_records.filter(user_type=user_type)
    
    if course_id:
        attendance_records = attendance_records.filter(course_id=course_id)
    
    # Order by date
    attendance_records = attendance_records.order_by('-date', 'user_type', 'user_name')
    
    # Get courses for filter dropdown
    courses = Course.objects.all()
    
    context = {
        'attendance_records': attendance_records,
        'courses': courses,
        'start_date': start_date,
        'end_date': end_date,
        'user_type': user_type,
        'selected_course': course_id,
    }
    
    return render(request, 'admin/attendance_report.html', context)
