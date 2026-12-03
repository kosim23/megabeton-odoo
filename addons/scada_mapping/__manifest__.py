{
    "name": "SCADA Mapping",
    "version": "19.0.1.0.0",
    "category": "Operations",
    "summary": "SCADA (MSSQL) Marka, Mikser va Obyekt/Haridor (INN) mapping jadvallari",
    "depends": ["base", "product", "fleet"],
    "data": [
        "security/ir.model.access.csv",
        "views/scada_mapping_views.xml",
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}