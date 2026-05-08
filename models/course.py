from odoo import models, fields
class Course(models.Model):
    _name = 'student.course'
    _description = 'Coursess'

    name = fields.Char(string = "Course Name", required=True)
    student_ids = fields.One2many( 'student.student',
                                  'course_id',
                                  string="students"
                                  )
