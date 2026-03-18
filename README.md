# Mohamed Asick — Portfolio with Django Admin Panel

## What This Does
Your portfolio website is now powered by Django. All content (projects, bio, skills, education) is stored in a database and editable through a secure admin panel at `/admin`.

---

## Folder Structure
```
portfolio_django/
├── manage.py                  ← Run Django commands from here
├── setup.sh                   ← One-click setup script
├── myportfolio/
│   ├── settings.py            ← Django settings
│   └── urls.py                ← URL routing
├── portfolio/
│   ├── models.py              ← Database models (Profile, Skills, Projects, Education)
│   ├── admin.py               ← Admin panel configuration
│   ├── views.py               ← Renders the portfolio page
│   └── migrations/            ← Database migrations
├── templates/
│   └── portfolio/
│       └── index.html         ← Dynamic portfolio template
└── static/
    ├── css/
    │   └── styles.css         ← Copy your styles.css here
    ├── js/
    │   └── demo.js            ← Copy your demo.js here
    └── images/                ← Copy ALL your images here
        ├── a.jpeg
        ├── passport photo.jpg
        ├── certiilogo.jpg
        ├── html image.png
        ├── css image.png
        └── ... (all other images)
```

---

## Setup Instructions

### Step 1 — Requirements
Make sure Python 3.8+ is installed:
```bash
python --version
```

### Step 2 — Copy your static files
Copy all your image files into `static/images/`, your CSS into `static/css/styles.css`, and `demo.js` into `static/js/demo.js`.

### Step 3 — Run setup
```bash
cd portfolio_django
bash setup.sh
```
This will:
- Install Django
- Create the database
- Ask you to create an **admin username & password**
- Seed your portfolio data automatically

### Step 4 — Start the server
```bash
python manage.py runserver
```

### Step 5 — Open in browser
| URL | What you see |
|-----|-------------|
| `http://127.0.0.1:8000/` | Your portfolio website |
| `http://127.0.0.1:8000/admin/` | Admin panel (login required) |

---

## Using the Admin Panel

Go to `http://127.0.0.1:8000/admin/` and log in with the credentials you created.

### What you can edit:

#### Profile
- Your name, title, tagline
- Bio paragraphs (1, 2, 3)
- Email, phone, location
- Social media links (Instagram, LinkedIn, GitHub)
- Resume filename

#### Education
- Add / edit / delete education entries
- Drag to reorder using the `order` field

#### Skills
- Add / remove skills
- Change image filename
- Toggle active/inactive without deleting
- Reorder using the `order` field

#### Projects
- Add / edit / delete projects
- Change icon (FontAwesome class)
- Edit tech stack tags
- Edit up to 3 bullet points
- Add/remove GitHub link
- Toggle active/inactive
- Reorder using the `order` field

---

## Deploying to Production
When you're ready to go live (e.g. on PythonAnywhere, Railway, or a VPS):

1. In `settings.py`, change:
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['yourdomain.com']
   SECRET_KEY = 'your-new-random-secret-key'
   ```
2. Run `python manage.py collectstatic`
3. Use **gunicorn** or **uWSGI** as the server

---

## Requirements
```
Django>=4.2
```
Install with: `pip install django`
