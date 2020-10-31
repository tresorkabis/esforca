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
    promotion = fields.Many2one('esforca.promotion', string="Promotion", required=True)
    enseignant = fields.Many2one('esforca.enseignant', string="Enseignant", required=True)
    ponderation = fields.Integer(string="Pondération")
    points = fields.One2many('esforca.point','cours',"Points")

    @api.depends('name', 'promotion')
    def _compute_complete_name(self):
        for c in self:
            if c.promotion:
                c.complete_name = '%s (%s)' % (c.name, c.promotion.complete_name)
            else:
                c.complete_name = c.name
    
cours()

class point(models.Model):
    _name = 'esforca.point'
    _description = "Les points"
    _rec_name = 'complete_name'
    _order = 'complete_name'
    
    name = fields.Char(string="Valeur", required=True)
    etudiant = fields.Many2one('esforca.etudiant', string="Etudiant", required=True)
    promotion = fields.Many2one('esforca.promotion', string="Promotion", required=True)
    cours = fields.Many2one('esforca.cours', string="Cours", required=True)
    complete_name = fields.Char("Point", compute='_compute_complete_name',
        store=True)
    
    @api.depends('name', 'etudiant', 'cours')
    def _compute_complete_name(self):
        for p in self:
            if p.section :
                p.complete_name = '%s %s' % (p.etudiant.name, p.cours.name)
            else:
                p.complete_name = p.etudiant.name
    
point()

class recours(models.Model):
    _name = 'esforca.recours'
    _description = "Les recours"
    
    name = fields.Char(string="Numéro", default = lambda self: self.env["ir.sequence"].next_by_code("esforca.recours"))
    etudiant = fields.Many2one('esforca.etudiant', string="Etudiant", required=True)
    cours = fields.Many2one('esforca.cours', string="Cours", required=True)
    enseignant = fields.Many2one('esforca.enseignant', string="Enseignant", required=True)
    promotion = fields.Many2one('esforca.promotion', string="Promotion", required=True)
    nature = fields.Selection([
                                ("O","Omission de cote"),
                                ("E","Cote erroné"),
                                ("A","Autres"),
                                ], string="Nature")
    description = fields.Text(string="Description")

    @api.onchange('cours')
    def onchangePromotion(self):
        if self.cours:
            self.enseignant = self.cours.enseignant
    
recours()

class enseignant(models.Model):
    _name = 'esforca.enseignant'
    _description = "Les enseignants"
    
    name = fields.Char(string="Nom", required=True)
    cours = fields.One2many('esforca.cours','enseignant',"Cours")
    recours = fields.One2many('esforca.recours','enseignant',"Recours")
    
enseignant()