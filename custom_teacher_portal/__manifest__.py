# -*- coding: utf-8 -*-
{
    'name': 'Custom Teacher Portal',
    'version': '1.0',
    'summary': 'A module to manage Teachers and their access to Portal users.',
    'author': 'Jules, The AI Odoo Developer',
    'category': 'Customizations/Security',
    'depends': ['base', 'portal'],
    'data': [
        'security/ir.model.access.csv',
        'security/teacher_security.xml',
        'views/school_menus.xml',
        'views/faculty_views.xml',
        'views/student_views.xml',
        'views/portal_templates.xml',
    ],
    'demo': [
        'data/demo_data.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
