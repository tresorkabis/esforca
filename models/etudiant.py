# -*- coding: utf-8 -*-

from odoo import models, fields, api

class etudiant(models.Model):
    _name = 'esforca.etudiant'
    _description = "Les etuiants"
    _rec_name = 'complete_name'
    _order = 'complete_name'
    
    name = fields.Char(string="Nom", required=True)
    postnom = fields.Char(string="Post-Nom")
    prenom = fields.Char(string="Prénom")
    complete_name = fields.Char("Etudiant", compute='_compute_complete_name',
        store=True)
    promotion = fields.Many2one('esforca.promotion', string="Promotion")
    section = fields.Many2one('esforca.section', string="Section")
    points = fields.One2many('esforca.point','etudiant',"Points")
    recours = fields.One2many('esforca.recours','etudiant',"Recours")
    photo = fields.Binary("Photo")

    @api.depends('name', 'postnom', 'prenom')
    def _compute_complete_name(self):
        for e in self:
            if e.postnom and e.prenom :
                e.complete_name = '%s %s %s' % (e.name, e.postnom, e.prenom)
            else:
                e.complete_name = e.name
    
    @api.onchange('promotion')
    def onchangePromotion(self):
        if self.promotion:
            self.section = self.promotion.section
etudiant()

class promotion(models.Model):
    _name = 'esforca.promotion'
    _description = "Les promotions"
    _rec_name = 'complete_name'
    _order = 'complete_name'
    
    name = fields.Char(string="Promotion", required=True)
    section = fields.Many2one('esforca.section', string="Section", required=True)
    etudiants = fields.One2many('esforca.etudiant','promotion',"Etudiants")
    cours = fields.One2many('esforca.cours','promotion',"Cours")
    complete_name = fields.Char("Promotion", compute='_compute_complete_name',
        store=True)
    
    @api.depends('name', 'section')
    def _compute_complete_name(self):
        for p in self:
            if p.section :
                p.complete_name = '%s %s ' % (p.name, p.section.name)
            else:
                p.complete_name = p.name
    
promotion()

class section(models.Model):
    _name = 'esforca.section'
    _description = "Les sections"
    
    name = fields.Char(string="Section", required=True)
    description = fields.Char(string="Description")
    promotions = fields.One2many('esforca.promotion','section',"Promotions")
    etudiants = fields.One2many('esforca.etudiant','section',"Etudiants")
    
section()