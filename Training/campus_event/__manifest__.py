{
    "name": "Campus Events",
    "summary": "Manage campus club events and student registrations",
    "description": "Campus club event registration: events, clubs, tags and students.",
    "version": "1.0",
    "category": "Marketing/Events",
    "author": "Your Name",
    "license": "LGPL-3",
    "depends": ["base"],
    "data": [
        "security/res_groups.xml",
        "security/ir.access.csv",
        "views/campus_event_views.xml",
        "views/campus_event_menus.xml",
    ],
    "demo": [
        "demo/demo.xml",
    ],
    "application": True,
    "installable": True,
}
