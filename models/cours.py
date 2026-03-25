# -*- coding: utf-8 -*-

from odoo import models, fields, api


class cours(models.Model):
    _name = 'esforca.cours'
    _description = "Les cours"
    _rec_name = 'complete_name'
    _order = 'complete_name'

    name = fields.Char(string="Titre", required=True)
    complete_name = fields.Char("Cours", compute='_compute_complete_name',
                                store=True)
    promotion = fields.Many2one(
        'esforca.promotion', string="Promotion", required=True)
    enseignant = fields.Many2one(
        'esforca.enseignant', string="Enseignant", required=True)
    ponderation = fields.Integer(string="Pondération")
    etudiants = fields.Many2many('esforca.etudiant', string="Etudiants")
    etudiants_r = fields.Many2many('esforca.etudiant', string="Etudiants")
    nombre = fields.Integer("Nombre d'étudiants", default=0,
                            compute='_compute_etudiant', readonly=True)
    volume = fields.Integer("Volume horaire", default=0,
                            compute='_compute_volume', readonly=True)

    @api.depends('etudiants')
    def _compute_etudiant(self):
        for record in self:
            if record.etudiants:
                record.nombre = len(record.etudiants)

    @api.depends('ponderation')
    def _compute_volume(self):
        for record in self:
            if record.ponderation:
                record.volume = record.ponderation * 15

    @api.depends('name', 'promotion')
    def _compute_complete_name(self):
        for c in self:
            if c.promotion:
                c.complete_name = '%s (%s)' % (c.name, c.promotion.name)
            else:
                c.complete_name = c.name

    @api.multi
    def _get_report_base_filename(self):
        self.ensure_one()
        return "Fiche_"+self.name+"_"+self.enseignant.name+"_"+self.promotion.name

    @api.multi
    def _get_report_fiche_filename(self):
        self.ensure_one()
        return "Fiche_"+self.name+"_"+self.promotion.name


cours()

class payements(models.Model):
    _name = "esforca.payements"
    _description = "Les payements"

    name = fields.Char(string="Numéro", default=lambda self: self.env["ir.sequence"].next_by_code("esforca.payements"))
    etudiant = fields.Many2one('esforca.etudiant', string="Etudiant", required=True)
    image = fields.Binary("Image")
    montant = fields.Integer(string="Montant", default=0)
    promotion = fields.Many2one('esforca.promotion', string="Promotion", required=True)
    datePayement = fields.Date(default=fields.Datetime.now)

    @api.onchange('etudiant')
    def onchangeEtudiant(self):
        if self.etudiant:
            self.promotion = self.etudiant.promotion


class recours(models.Model):
    _name = 'esforca.recours'
    _description = "Les recours"

    name = fields.Char(
        string="Numéro", default=lambda self: self.env["ir.sequence"].next_by_code("esforca.recours"))
    etudiant = fields.Many2one(
        'esforca.etudiant', string="Etudiant", required=True)
    cours = fields.Many2one('esforca.cours', string="Cours", required=True)
    enseignant = fields.Many2one(
        'esforca.enseignant', string="Enseignant", required=True)
    promotion = fields.Many2one(
        'esforca.promotion', string="Promotion", required=True)
    user_id = fields.Many2one(
        'res.users', string="Enregistré par", default=lambda self: self.env.user)
    nature = fields.Selection([
        ("O", "Omission de cote"),
        ("C", "Erreur de calcul"),
        ("E", "Cote erroné"),
        ("A", "Autres"),
    ], string="Type")
    description = fields.Text(string="Description")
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

    @api.onchange('cours')
    def onchangePromotion(self):
        if self.cours:
            self.enseignant = self.cours.enseignant

    @api.onchange('etudiant')
    def onchangeEtudiant(self):
        if self.etudiant:
            self.mention = self.etudiant.mention


recours()


class enseignant(models.Model):
    _name = 'esforca.enseignant'
    _description = "Les enseignants"

    name = fields.Char(string="Nom", required=True)
    cours = fields.One2many('esforca.cours', 'enseignant', "Cours")
    recours = fields.One2many('esforca.recours', 'enseignant', "Recours")

    @api.multi
    def _get_report_base_filename(self):
        self.ensure_one()
        return "Recours_"+self.name

    @api.multi
    def _get_report_filename(self):
        self.ensure_one()
        return "Charge_"+self.name


enseignant()
