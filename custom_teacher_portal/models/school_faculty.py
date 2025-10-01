# -*- coding: utf-8 -*-

from odoo import models, fields

class SchoolFaculty(models.Model):
    _name = 'school.faculty'
    _description = 'School Faculty'
    _order = 'name'

    name = fields.Char(string='Name', required=True)
    subject = fields.Char(string='Subject')
    student_ids = fields.One2many('school.student', 'faculty_id', string='Students')
