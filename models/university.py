from odoo import api, fields, models
from odoo.exceptions import ValidationError


class StudentUniversity(models.Model):
    _name = 'student.university'
    _description = 'University / Institution'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name asc'

    name = fields.Char(string='University Name', required=True, tracking=True)
    code = fields.Char(string='Code', size=10, tracking=True)
    country_id = fields.Many2one('res.country', string='Country', tracking=True)
    state_id = fields.Many2one(
        'res.country.state', string='State',
        domain="[('country_id', '=', country_id)]",
    )
    website = fields.Char(string='Website')
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    address = fields.Text(string='Address')
    active = fields.Boolean(default=True)
    student_ids = fields.One2many('student.student', 'university_id', string='Students')
    student_count = fields.Integer(
        string='Students', compute='_compute_student_count', store=True,
    )

    @api.depends('student_ids')
    def _compute_student_count(self):
        for rec in self:
            rec.student_count = len(rec.student_ids)

    def action_view_students(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Students',
            'res_model': 'student.student',
            'view_mode': 'list,form',
            'domain': [('university_id', '=', self.id)],
            'context': {'default_university_id': self.id},
        }

    @api.constrains('code')
    def _check_code_unique(self):
        for rec in self:
            if rec.code:
                duplicate = self.search([('code', '=', rec.code), ('id', '!=', rec.id)])
                if duplicate:
                    raise ValidationError(
                        f"University code '{rec.code}' already exists."
                    )
