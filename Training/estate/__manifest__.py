{
    "name": "Real Estate",
    "summary": "Manage real estate properties, offers and tags",
    "description": "Real estate management demo: properties, offers, property types and tags.",
    "version": "1.0",
    "category": "Sales/Sales",
    "author": "Your Name",
    "license": "LGPL-3",
    "depends": ["base"],
    "data": [
        "security/res_groups.xml",
        "security/ir.access.csv",
        "views/estate_property_views.xml",
        "views/estate_menus.xml",
    ],
    "demo": [
        "demo/demo.xml",
    ],
    "application": True,
    "installable": True,
}
