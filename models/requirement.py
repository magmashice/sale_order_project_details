from odoo import fields, models

class SaleOrderRequirement(models.Model):
    _name = 'sale.order.requirement'
    _description = 'Sale Order Requirement'

    name = fields.Char(string='Requirement', required=True)
    sale_order_id = fields.Many2one(
        'sale.order',
        string='Sale Order',
        required=True,
        ondelete='cascade',
    )
    requirement_type = fields.Selection(
        selection=[
            ('functional', 'Functional'),
            ('technical', 'Technical'),
            ('report', 'Report'),
            ('integration', 'Integration'),
        ],
        string='Type',
        required=True,
    )
    estimated_hours = fields.Float(string='Estimated Hours', digits=(16, 2))
    completed = fields.Boolean(string='Completed', default=False)
    assigned_user_id = fields.Many2one('res.users', string='Assigned User')
    notes = fields.Text(string='Notes')