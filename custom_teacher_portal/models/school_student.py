# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError
from odoo.fields import Command

class SchoolStudent(models.Model):
    _name = 'school.student'
    _description = 'School Student'
    _order = 'name'

    name = fields.Char(string='Name', required=True)
    email = fields.Char(string='Email')
    date_of_birth = fields.Date(string='Date of Birth')
    faculty_id = fields.Many2one('school.faculty', string='Assigned Faculty')
    user_id = fields.Many2one('res.users', string='Portal User', copy=False, readonly=True)

    def action_create_portal_user(self):
        """
        This method is called when the 'Create Portal User' button is clicked.
        It creates a new portal user for the student if one doesn't already exist.
        """
        # Ensure we are working with a single student record
        self.ensure_one()

        if self.user_id:
            raise UserError(_("This student already has a linked portal user."))
        if not self.email:
            raise UserError(_("The student must have an email address to create a portal user."))

        # Create the user with sudo() to bypass access rights of the current user (e.g., a Teacher)
        # The user will be created in the 'Portal' group.
        new_user = self.env['res.users'].with_context(no_reset_password=True).sudo().create({
            'name': self.name,
            'login': self.email,
            'email': self.email,
            'groups_id': [Command.set([self.env.ref('base.group_portal').id])],
            'company_id': self.env.company.id,
            'company_ids': [Command.set([self.env.company.id])],
        })

        # Link the new user to the student record.
        # Use sudo() to write to the readonly field, making the privileged operation explicit.
        self.sudo().user_id = new_user.id

        # Return an action to show a notification.
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': _('User Created'),
                'message': _('A portal user has been successfully created for %s.') % self.name,
                'sticky': False,
                'type': 'success',
            }
        }