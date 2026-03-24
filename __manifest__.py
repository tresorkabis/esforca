{
    "name": "ESFORCA",
    "summary": """ESFORCA Management System""",
    'sequence': 1,
    "version": '1.0',
    "category": 'Management',
    "license": "AGPL-3",
    "website": "http://www.esforca.cd",
    "author": "ESFORCA",
    "contributors": [
        "Trésor KABISAYI <tresorkabis@gmail.com>",
        "Cédrick NSENDA <tresorkabis@gmail.com>",
    ],
    "depends": [
        'base',
    ],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "report/report_templates.xml",
        "data/sequence.xml",
        "views/esforca_menu.xml",
        "views/etudiant_views.xml",
        "views/promotion_views.xml",
        "views/cours_views.xml",
        "views/recours_views.xml",
        "views/enseignant_views.xml",
        "report/recours_enseignant.xml",
        "report/fiche_prestation.xml",
        "report/fiche_misession.xml",
        "report/liste_etudiant.xml",
        "report/fiche_session_recup.xml",
        "report/charge_horaire.xml",
        "report/liste_tfc.xml",
    ],
    "demo": [
    ],
    "qweb": [
        # "static/src/xml/*.xml",
    ],
    "images": [
        # 'static/description/banner.png'
    ],
    "external_dependencies": {
        "python": [],
        "bin": [],
    },
    "application": True,
    "installable": True,
}
