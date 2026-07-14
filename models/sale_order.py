from odoo import api, fields, models

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    project_reference = fields.Char(string='Project Reference')
    project_priority = fields.Selection(
        selection=[
            ('low', 'Low'),
            ('normal', 'Normal'),
            ('high', 'High'),
        ],
        string='Project Priority',
        default='normal',
        required=False,
    )
    is_urgent = fields.Boolean(string='Urgent')
    estimated_hours = fields.Float(string='Estimated Hours', digits=(16, 2))
    team_size = fields.Integer(string='Team Size')
    project_budget = fields.Monetary(
        string='Project Budget',
        currency_field='currency_id',
    )
    expected_start_date = fields.Date(string='Expected Start Date')
    expected_delivery_datetime = fields.Datetime(string='Expected Delivery Date')
    project_manager_id = fields.Many2one(
        'res.users',
        string='Project Manager',
    )
    technology_ids = fields.Many2many(
        'sale.project.technology',
        string='Technologies',
    )
    requirement_ids = fields.One2many(
        'sale.order.requirement',
        'sale_order_id',
        string='Requirements',
    )
    project_description = fields.Html(string='Project Description')

    # Computed fields (stored)
    requirement_count = fields.Integer(
        string='Requirement Count',
        compute='_compute_requirement_stats',
        store=True,
    )
    total_requirement_hours = fields.Float(
        string='Total Requirement Hours',
        compute='_compute_requirement_stats',
        store=True,
        digits=(16, 2),
    )
    
    @api.depends('requirement_ids', 'requirement_ids.estimated_hours')
    def _compute_requirement_stats(self):
        for order in self:
            order.requirement_count = len(order.requirement_ids)
            order.total_requirement_hours = sum(
                order.requirement_ids.mapped('estimated_hours')
            )