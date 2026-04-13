# EduTrack — Odoo 19 Student Management Module

A custom Odoo 19 module to centralize student data, track academic progress, and manage university relationships with a clean UI and role-based access.

---

## Features

- **Student Lifecycle** — Draft → Enrolled → Graduated flow with status bar and action buttons
- **Auto-generated Student ID** — Sequence-based IDs in `STU/YYYY/NNNN` format
- **University Management** — Institution master data with live student count smart button
- **Skill Tagging** — Color-coded skill tags organized by category (Programming, Data, Design, etc.)
- **Emergency Contacts** — One2many contact persons per student with primary contact enforcement
- **GPA Tracking** — Validated 0.00–4.00 GPA with enrollment and graduation dates
- **Multiple Views** — List, Kanban (grouped by state), and Form views
- **Chatter & Activities** — Full mail thread and activity support on students and universities
- **Role-based Access** — Separate User and Manager permission groups

---

## Models

| Model | Description |
|---|---|
| `student.student` | Core student record |
| `student.university` | University / institution master |
| `student.skill` | Individual skill tags |
| `student.skill.category` | Skill grouping categories |
| `student.contact.person` | Emergency contacts per student |

---

## Module Structure

```
student_management/
├── models/
│   ├── student.py           # Core student model with lifecycle
│   ├── university.py        # University with student count
│   ├── skill.py             # Skill & skill category models
│   └── contact_person.py    # Emergency contact model
├── views/
│   ├── student_views.xml    # Form, List, Kanban, Search
│   ├── university_views.xml # University form & list
│   ├── skill_views.xml      # Skill & category views
│   └── menus.xml            # Navigation menus
├── security/
│   ├── security.xml         # Groups: User / Manager
│   └── ir.model.access.csv  # Model-level ACL
├── data/
│   ├── sequence_data.xml    # STU/YYYY/NNNN sequence
│   └── skill_data.xml       # Pre-loaded skill categories & skills
└── static/description/
    └── icon.png
```

---

## Installation

1. Clone or copy the `student_management` folder into your Odoo `addons` path.
2. Restart the Odoo server.
3. Enable developer mode in Settings.
4. Go to **Apps → Update Apps List**, then search for **EduTrack** and install.

Or via CLI:

```bash
python odoo-bin -c odoo.conf -i student_management
```

To upgrade after changes:

```bash
python odoo-bin -c odoo.conf -u student_management
```

---

## Requirements

| Dependency | Version |
|---|---|
| Odoo | 19.0 |
| Python | 3.10+ |
| Odoo modules | `base`, `mail` |

---

## Access Rights

| Group | Permissions |
|---|---|
| EduTrack / User | Read & write students; read configuration |
| EduTrack / Manager | Full CRUD on all models |

Administrators are automatically assigned the Manager group on install.

---

## Author

**Pravinda liyanage**

---

## License

[LGPL-3](https://www.gnu.org/licenses/lgpl-3.0.en.html)
