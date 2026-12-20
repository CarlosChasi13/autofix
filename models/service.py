from odoo import models, fields

class Service(models.Model):
    _name="autofix.service"
    _description="Workshop Services"
    
    name=fields.Char(string="Name", required=True)
    description=fields.Text(string="Description")
    price=fields.Float(string="Price")
    vehicle_ids=fields.Many2many(comodel_name="autofix.vehicle", string="Compatible Vehicles")
    