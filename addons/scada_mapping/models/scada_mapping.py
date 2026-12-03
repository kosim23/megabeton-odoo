from odoo import api, fields, models


class ScadaMarkaMapping(models.Model):
    _name = "scada.marka.mapping"
    _description = "SCADA Marka Mapping"
    _order = "scada_marka"

    scada_marka = fields.Char(string="SCADA Marka", required=True, index=True)
    product_id = fields.Many2one(
        "product.product",
        string="Odoo Mahsulot (Marka)",
        required=True,
    )
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ("scada_marka_uniq", "unique(scada_marka)", "Bu SCADA Marka allaqachon mapping qilingan!"),
    ]


class ScadaMikserMapping(models.Model):
    _name = "scada.mikser.mapping"
    _description = "SCADA Mikser Mapping"
    _order = "scada_mikser"

    scada_mikser = fields.Char(string="SCADA Mikser", required=True, index=True)
    vehicle_id = fields.Many2one(
        "fleet.vehicle",
        string="Odoo Avto / Mikser",
        required=True,
    )
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ("scada_mikser_uniq", "unique(scada_mikser)", "Bu SCADA Mikser allaqachon mapping qilingan!"),
    ]


class ScadaObyektMapping(models.Model):
    _name = "scada.obyekt.mapping"
    _description = "SCADA Obyekt va Haridor (INN) Mapping"
    _order = "scada_obyekt"

    scada_obyekt = fields.Char(string="SCADA Obyekt", required=True, index=True)
    partner_id = fields.Many2one(
        "res.partner",
        string="Haqiqiy Haridor (Korxona)",
        required=True,
    )
    inn = fields.Char(
        string="Korxona INN (STIR)",
        related="partner_id.vat",
        store=True,
        readonly=False,
    )
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ("scada_obyekt_uniq", "unique(scada_obyekt)", "Bu SCADA Obyekt allaqachon mapping qilingan!"),
    ]

    @api.onchange("inn")
    def _onchange_inn(self):
        if self.partner_id and self.inn != self.partner_id.vat:
            self.partner_id.vat = self.inn