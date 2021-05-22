# -*- coding: utf-8 -*-

from odoo import models, fields, api

class etudiant(models.Model):
    _name = 'esforca.etudiant'
    _description = "Les etudiants"
    _rec_name = 'name'
    _order = 'name'
    
    name = fields.Char(string="Nom", required=True)
    promotion = fields.Many2one('esforca.promotion', string="Promotion")
    recours = fields.One2many('esforca.recours','etudiant',"Recours")
    photo = fields.Binary("Photo")
    mention = fields.Selection([
                                ("GD","GD"),
                                ("D","D"),
								("ATFC","ATFC"),
                                ("C","C"),
								("S","S"),
                                ("A","A"),
                                ("AA","AA"),
                                ("NAF","NAF"),
                                ("ANAF","ANAF"),
                                ], string="Mention")

etudiant()

class promotion(models.Model):
    _name = 'esforca.promotion'
    _description = "Les promotions"
    _rec_name = 'name'
    _order = 'name'
    
    name = fields.Char(string="Promotion", required=True)
    etudiants = fields.One2many('esforca.etudiant','promotion',"Etudiants")
    cours = fields.One2many('esforca.cours','promotion',"Cours")
    
promotion()