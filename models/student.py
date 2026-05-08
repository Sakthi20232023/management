from odoo import models, fields

class Student(models.Model):
    _name = 'student.student'
    _description = 'Studentss'

    name = fields.Char(string="Name", required=True)
    age = fields.Integer(string="Age")
    email = fields.Char(string="Email")
    course_id = fields.Many2one( 'student.course',string="Course")
    
