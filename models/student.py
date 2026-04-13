from odoo import api, fields, models
from odoo.exceptions import ValidationError
from dateutil.relativedelta import relativedelta


class Student(models.Model):
    _name = 'student.student'
    _description = 'Student'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'student_id asc'
    _rec_name = 'name'

    # ── Identity ─────────────────────────────────────────────────────────────
    student_id = fields.Char(
        string='Student ID', required=True, copy=False,
        readonly=True, default='New', tracking=True,
    )
    name = fields.Char(string='Full Name', required=True, tracking=True)
    image = fields.Image(string='Photo', max_width=256, max_height=256)

    # ── Personal details ─────────────────────────────────────────────────────
    date_of_birth = fields.Date(string='Date of Birth', tracking=True)
    age = fields.Integer(string='Age', compute='_compute_age', store=True)
    gender = fields.Selection(
        selection=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')],
        string='Gender', tracking=True,
    )
    nationality_id = fields.Many2one('res.country', string='Nationality')

    # ── Contact ───────────────────────────────────────────────────────────────
    email = fields.Char(string='Email', tracking=True)
    phone = fields.Char(string='Phone', tracking=True)
    address = fields.Text(string='Address')

    # ── Academic ─────────────────────────────────────────────────────────────
    university_id = fields.Many2one(
        'student.university', string='University', tracking=True,
        ondelete='restrict',
    )
    enrollment_date = fields.Date(string='Enrollment Date', tracking=True)
    graduation_date = fields.Date(string='Expected Graduation', tracking=True)
    gpa = fields.Float(string='GPA', digits=(4, 2), tracking=True)
    major = fields.Char(string='Major / Course', tracking=True)

    # ── Skills ────────────────────────────────────────────────────────────────
    skill_ids = fields.Many2many(
        'student.skill', 'student_skill_rel', 'student_id', 'skill_id',
        string='Skills',
    )

    # ── Contacts ─────────────────────────────────────────────────────────────
    contact_person_ids = fields.One2many(
        'student.contact.person', 'student_id', string='Emergency Contacts',
    )

    # ── Status ────────────────────────────────────────────────────────────────
    state = fields.Selection(
        selection=[
            ('draft', 'Draft'),
            ('enrolled', 'Enrolled'),
            ('graduated', 'Graduated'),
            ('suspended', 'Suspended'),
        ],
        string='Status', default='draft', required=True,
        tracking=True, copy=False,
    )
    active = fields.Boolean(default=True)
    notes = fields.Html(string='Internal Notes')

    # ── Computed counts for smart buttons ────────────────────────────────────
    skill_count = fields.Integer(compute='_compute_skill_count', string='Skills')
    contact_count = fields.Integer(compute='_compute_contact_count', string='Contacts')

    # ─────────────────────────────────────────────────────────────────────────
    # ORM overrides
    # ─────────────────────────────────────────────────────────────────────────

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('student_id', 'New') == 'New':
                vals['student_id'] = self.env['ir.sequence'].next_by_code(
                    'student.student'
                ) or 'New'
        return super().create(vals_list)

    # ─────────────────────────────────────────────────────────────────────────
    # Computed fields
    # ─────────────────────────────────────────────────────────────────────────

    @api.depends('date_of_birth')
    def _compute_age(self):
        today = fields.Date.today()
        for rec in self:
            if rec.date_of_birth:
                delta = relativedelta(today, rec.date_of_birth)
                rec.age = delta.years
            else:
                rec.age = 0

    def _compute_skill_count(self):
        for rec in self:
            rec.skill_count = len(rec.skill_ids)

    def _compute_contact_count(self):
        for rec in self:
            rec.contact_count = len(rec.contact_person_ids)

    # ─────────────────────────────────────────────────────────────────────────
    # Constraints
    # ─────────────────────────────────────────────────────────────────────────

    @api.constrains('gpa')
    def _check_gpa(self):
        for rec in self:
            if rec.gpa < 0.0 or rec.gpa > 4.0:
                raise ValidationError('GPA must be between 0.00 and 4.00.')

    @api.constrains('enrollment_date', 'graduation_date')
    def _check_dates(self):
        for rec in self:
            if rec.enrollment_date and rec.graduation_date:
                if rec.graduation_date < rec.enrollment_date:
                    raise ValidationError(
                        'Graduation date cannot be before enrollment date.'
                    )

    # ─────────────────────────────────────────────────────────────────────────
    # State transitions
    # ─────────────────────────────────────────────────────────────────────────

    def action_enroll(self):
        for rec in self:
            rec.state = 'enrolled'
            if not rec.enrollment_date:
                rec.enrollment_date = fields.Date.today()

    def action_graduate(self):
        for rec in self:
            rec.state = 'graduated'

    def action_suspend(self):
        for rec in self:
            rec.state = 'suspended'

    def action_reset_draft(self):
        for rec in self:
            rec.state = 'draft'

    def action_open_skills(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Skills',
            'res_model': 'student.skill',
            'view_mode': 'list,form',
            'domain': [('id', 'in', self.skill_ids.ids)],
        }

    def action_open_contacts(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Emergency Contacts',
            'res_model': 'student.contact.person',
            'view_mode': 'list,form',
            'domain': [('student_id', '=', self.id)],
            'context': {'default_student_id': self.id},
        }
