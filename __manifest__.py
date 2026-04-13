{
    'name': 'EduTrack',
    'version': '19.0.1.0.0',
    'category': 'Education',
    'summary': 'Centralized student profile, skills, and institutional management',
    'description': """
EduTrack
========
A comprehensive module to manage student records, academic institutions,
skill sets, and emergency contacts in one unified platform.

Features:
---------
* Student profile with enrollment lifecycle (Draft → Enrolled → Graduated)
* Auto-generated Student ID via sequence
* University / institution master data with student count
* Skill tagging with category grouping
* Emergency contact persons per student
* GPA tracking and academic notes
* Kanban & List views for quick navigation
    """,
    'author': 'Pravin Daliyanage',
    'website': 'https://github.com/pravindaliyanage',
    'license': 'LGPL-3',
    'depends': ['base', 'mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'data/skill_data.xml',
        'views/university_views.xml',
        'views/skill_views.xml',
        'views/student_views.xml',
        'views/menus.xml',
    ],
    'demo': [],
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
