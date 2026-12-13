# -*- coding: utf-8 -*-
from odoo import models

from ..models.elite_api import DEFAULT_URL


class AlmacenesEliteHowto(models.TransientModel):
    """«How it works»: what buying from Almacenes Elite from Odoo looks like, before signing up (nothing is sent)."""
    _name = 'almacenes.elite.howto'
    _description = 'How buying from Almacenes Elite works'

    def action_open_shop(self):
        # the settings are for administrators only: the address of the shop is read directly
        base = (self.env.company.sudo().ea_api_url or DEFAULT_URL).rstrip('/')
        return {'type': 'ir.actions.act_url', 'url': base + '/shop', 'target': 'new'}

    def action_signup(self):
        return self.env['ir.actions.act_window']._for_xml_id('almacenes_elite_connector.action_almacenes_elite_signup')
