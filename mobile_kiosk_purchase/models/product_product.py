# Copyright (C) 2026 - Today: GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).


from odoo import _, models


class ProductProduct(models.Model):
    _inherit = "product.product"

    def mk_purchase_product_product_select_with_supplier(self):
        self.ensure_one()
        return self.env["mobile.kiosk.purchase"]._hook_after_product_product_selection(
            self, self.env.context.get("mk_purchase_supplier_id"), with_partner=True
        )

    def mk_purchase_product_product_select_without_supplier(self):
        self.ensure_one()
        if self.seller_ids:
            partner = self.seller_ids[0].partner_id
            return self.env[
                "mobile.kiosk.purchase"
            ]._hook_after_product_product_selection(
                self, partner.id, with_partner=False
            )
        else:
            self.env.user.notify_danger(
                title=_("Product has no seller"),
                message=_(
                    "No seller has been found four the product '%(product_name)s'.",
                    product_name=self.name,
                ),
            )
