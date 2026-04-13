from odoo import fields, models


class StudentSkillCategory(models.Model):
    _name = 'student.skill.category'
    _description = 'Skill Category'
    _order = 'name asc'

    name = fields.Char(string='Category', required=True)
    skill_ids = fields.One2many('student.skill', 'category_id', string='Skills')
    skill_count = fields.Integer(string='Skills', compute='_compute_skill_count')

    def _compute_skill_count(self):
        for rec in self:
            rec.skill_count = len(rec.skill_ids)


class StudentSkill(models.Model):
    _name = 'student.skill'
    _description = 'Student Skill'
    _order = 'category_id, name asc'

    name = fields.Char(string='Skill', required=True)
    category_id = fields.Many2one(
        'student.skill.category', string='Category', ondelete='set null',
    )
    color = fields.Integer(string='Color Index', default=0)
    description = fields.Text(string='Description')
    student_count = fields.Integer(
        string='Students', compute='_compute_student_count',
    )

    def _compute_student_count(self):
        StudentSkill = self.env['student.student']
        for rec in self:
            rec.student_count = StudentSkill.search_count(
                [('skill_ids', 'in', rec.id)]
            )
