#!/usr/bin/env python
"""
Script to add sample courses to the Smart Education System
"""

import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_education_system.settings')
django.setup()

from admin_panel.models import Course, Trainer

def add_sample_courses():
    """Add sample courses to the database"""
    
    # First, check if we have trainers
    trainers = Trainer.objects.all()
    if not trainers.exists():
        print("No trainers found. Please add trainers first.")
        return
    
    # Get the first trainer as default
    default_trainer = trainers.first()
    
    # Sample courses data
    sample_courses = [
        {
            'name': 'Introduction to Python Programming',
            'description': 'Learn the basics of Python programming language, including variables, loops, functions, and object-oriented programming concepts.',
            'trainer': default_trainer,
            'image_url': 'https://res.cloudinary.com/ds3wuvkwo/image/upload/v1731438000/python-course.jpg'
        },
        {
            'name': 'Web Development Fundamentals',
            'description': 'Master the fundamentals of web development including HTML, CSS, and JavaScript to build interactive websites.',
            'trainer': default_trainer,
            'image_url': 'https://res.cloudinary.com/ds3wuvkwo/image/upload/v1731438000/web-development-course.jpg'
        },
        {
            'name': 'Data Science with Python',
            'description': 'Explore data analysis, visualization, and machine learning techniques using Python libraries like Pandas, NumPy, and Scikit-learn.',
            'trainer': default_trainer,
            'image_url': 'https://res.cloudinary.com/ds3wuvkwo/image/upload/v1731438000/data-science-course.jpg'
        },
        {
            'name': 'Advanced JavaScript',
            'description': 'Deep dive into advanced JavaScript concepts including closures, prototypes, async programming, and modern ES6+ features.',
            'trainer': default_trainer,
            'image_url': 'https://res.cloudinary.com/ds3wuvkwo/image/upload/v1731438000/javascript-course.jpg'
        },
        {
            'name': 'Artificial Intelligence Basics',
            'description': 'Introduction to AI concepts, machine learning algorithms, neural networks, and practical applications in various industries.',
            'trainer': default_trainer,
            'image_url': 'https://res.cloudinary.com/ds3wuvkwo/image/upload/v1731438000/ai-course.jpg'
        }
    ]
    
    # Add courses to database
    courses_added = 0
    for course_data in sample_courses:
        # Check if course already exists
        if not Course.objects.filter(name=course_data['name']).exists():
            Course.objects.create(**course_data)
            courses_added += 1
            print(f"Added course: {course_data['name']}")
        else:
            print(f"Course already exists: {course_data['name']}")
    
    print(f"\nSuccessfully added {courses_added} new courses!")
    print(f"Total courses in database: {Course.objects.count()}")

if __name__ == '__main__':
    add_sample_courses()