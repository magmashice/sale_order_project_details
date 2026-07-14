from odoo import fields, models

class SaleProjectTechnology(models.Model):
    _name = 'sale.project.technology'
    _description = 'Project Technology'
    _order = 'name'

    name = fields.Char(string='Technology', required=True)
    active = fields.Boolean(string='Active', default=True)
    description = fields.Text(string='Description')

    _sql_constraints = [
        ('name_unique', 'UNIQUE(name)', 'Technology name must be unique.'),
    ]