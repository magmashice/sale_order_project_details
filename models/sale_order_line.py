from odoo import api, fields, models

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    purchase_price = fields.Float(
        string='Unit Cost',
        digits='Product Price',
        help="The purchase cost of the product. Defaults to the product's standard price.",
    )

    margin = fields.Monetary(
        string='Margin',
        compute='_compute_margin',
        store=True,
        currency_field='currency_id',
    )

    margin_percent = fields.Float(
        string='Margin %',
        compute='_compute_margin',
        store=True,
        digits=(16, 2),
    )

    @api.depends('product_uom_qty', 'purchase_price', 'price_subtotal')
    def _compute_margin(self):
        for line in self:
            subtotal = line.price_subtotal
            cost = line.purchase_price * line.product_uom_qty if line.purchase_price else 0
            margin = subtotal - cost
            line.margin = margin
            line.margin_percent = (margin / subtotal) if subtotal else 0.0

    @api.onchange('product_id')
    def _onchange_product_id_purchase_price(self):
        """Set purchase_price from product's standard_price when product changes."""
        if self.product_id:
            self.purchase_price = self.product_id.standard_price