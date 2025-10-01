# -*- coding: utf-8 -*-

from odoo import http
from odoo.http import request
from odoo.addons.portal.controllers.portal import CustomerPortal, pager as portal_pager

class StudentPortal(CustomerPortal):

    def _prepare_home_portal_values(self, counters):
        """ Add student counts to the portal home page. """
        values = super()._prepare_home_portal_values(counters)
        # The original code had a bug here.
        # It checked for 'student_count' in counters, but that key is never added by the base method.
        # The correct approach is to calculate the count and add it to the values dict unconditionally.
        student_count = request.env['school.student'].search_count([
            ('user_id', '=', request.env.user.id)
        ])
        values['student_count'] = student_count
        return values

    @http.route(['/my/students', '/my/students/page/<int:page>'], type='http', auth="user", website=True)
    def portal_my_students(self, page=1, sortby=None, **kw):
        """ Display the list of students linked to the current user. """
        Student = request.env['school.student']
        domain = [('user_id', '=', request.env.user.id)]

        searchbar_sortings = {
            'name': {'label': 'Name', 'order': 'name asc'},
        }
        if not sortby:
            sortby = 'name'
        order = searchbar_sortings[sortby]['order']

        student_count = Student.search_count(domain)

        # Pager
        pager = portal_pager(
            url="/my/students",
            total=student_count,
            page=page,
            step=self._items_per_page
        )

        students = Student.search(domain, order=order, limit=self._items_per_page, offset=pager['offset'])

        values = self._prepare_portal_layout_values()
        values.update({
            'students': students,
            'page_name': 'student',
            'pager': pager,
            'default_url': '/my/students',
            'searchbar_sortings': searchbar_sortings,
            'sortby': sortby,
        })
        return request.render("custom_teacher_portal.portal_my_students", values)

    @http.route('/my/student/<int:student_id>', type='http', auth='user', website=True)
    def portal_my_student_detail(self, student_id, **kw):
        """ Display the details of a single student. """
        student = request.env['school.student'].browse(student_id)
        if not student.exists() or student.user_id != request.env.user:
            return request.redirect('/my')

        values = self._prepare_portal_layout_values()
        values.update({
            'student': student,
            'page_name': 'student',
        })
        return request.render("custom_teacher_portal.portal_student_page", values)
