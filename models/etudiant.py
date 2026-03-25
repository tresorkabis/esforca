# -*- coding: utf-8 -*-

from odoo import models, fields, api

class etudiant(models.Model):
    _name = 'esforca.etudiant'
    _description = "Les etudiants"
    _rec_name = 'name'
    _order = 'name'

    name = fields.Char(string="Nom", required=True)
    promotion = fields.Many2one('esforca.promotion', string="Promotion")
    recours = fields.One2many('esforca.recours', 'etudiant', "Recours")
    photo = fields.Binary("Photo")
    mention = fields.Selection([
        ("GD", "GD"),
        ("D", "D"),
        ("ATFC", "ATFC"),
        ("C", "C"),
        ("S", "S"),
        ("A", "A"),
        ("AA", "AA"),
        ("NAF", "NAF"),
        ("ANAF", "ANAF"),
    ], string="Mention")
    is_priseEnCharge = fields.Boolean(default=False)

etudiant()

class courssuivi(models.Model):
    _name = 'esforca.courssuivi'
    _description = "Les cours suivis"
    _rec_name = 'name'
    _order = 'name'

    name = fields.Char(string="Nom", required=True)
    name = fields.Char(
        string="Numéro", default=lambda self: self.env["ir.sequence"].next_by_code("esforca.recours"))

courssuivi()

class promotion(models.Model):
    _name = 'esforca.promotion'
    _description = "Les promotions"
    _rec_name = 'name'
    _order = 'name'

    name = fields.Char(string="Promotion", required=True)
    etudiants = fields.One2many('esforca.etudiant', 'promotion', "Etudiants")
    cours = fields.One2many('esforca.cours', 'promotion', "Cours")

    annee = fields.Char(string="Année Académique", required=True, default="2025 - 2026")
    frais = fields.Integer(string="Frais", default=350)

    @api.multi
    def _get_report_fiche_filename(self):
        self.ensure_one()
        return "Liste_"+self.name
    
    @api.multi
    def _get_report_fiche_tfcstage(self):
        self.ensure_one()
        return "Fiche Stage et TFC "+self.name

promotion()
