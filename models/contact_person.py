from odoo import api, fields, models
from odoo.exceptions import ValidationError


class StudentContactPerson(models.Model):
    _name = 'student.contact.person'
    _description = 'Student Emergency Contact'
    _order = 'sequence asc, name asc'

    sequence = fields.Integer(default=10)
    student_id = fields.Many2one(
        'student.student', string='Student', required=True, ondelete='cascade',
    )
    name = fields.Char(string='Full Name', required=True)
    relation = fields.Selection(
        selection=[
            ('father', 'Father'),
            ('mother', 'Mother'),
            ('guardian', 'Guardian'),
            ('sibling', 'Sibling'),
            ('spouse', 'Spouse'),
            ('other', 'Other'),
        ],
        string='Relation',
        required=True,
    )
    phone = fields.Char(string='Phone', required=True)
    email = fields.Char(string='Email')
    is_primary = fields.Boolean(string='Primary Contact', default=False)
    notes = fields.Char(string='Notes')

    @api.constrains('is_primary', 'student_id')
    def _check_single_primary(self):
        for rec in self:
            if rec.is_primary:
                others = self.search([
                    ('student_id', '=', rec.student_id.id),
                    ('is_primary', '=', True),
                    ('id', '!=', rec.id),
                ])
                if others:
                    raise ValidationError(
                        'Only one primary contact is allowed per student.'
                    )
