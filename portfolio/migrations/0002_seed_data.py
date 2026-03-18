from django.db import migrations


def seed_data(apps, schema_editor):
    Profile = apps.get_model('portfolio', 'Profile')
    Education = apps.get_model('portfolio', 'Education')
    Skill = apps.get_model('portfolio', 'Skill')
    Project = apps.get_model('portfolio', 'Project')

    # Profile
    Profile.objects.create(
        name="Mohamed Asick A",
        title="Front End Developer & C++ Developer",
        tagline='"First, solve the problem. Then, write the code."',
        bio_paragraph_1="Hello! I'm Mohamed Asick, a passionate Full Stack Developer with a strong foundation in both front-end and back-end technologies. I hold a degree in Computer Science and Engineering from Kings College of Engineering, where I developed a deep interest in building dynamic web applications and creating innovative solutions.",
        bio_paragraph_2="My expertise includes HTML, CSS, JavaScript. I also have experience in database management with SQL, enabling me to efficiently handle data and optimize application performance. As an aspiring Data Analyst, I am keen on leveraging data-driven insights to enhance user experiences and make informed decisions.",
        bio_paragraph_3="In my free time, I enjoy exploring advancements in generative AI and participating in open-source projects.",
        email="mohamedasick199@gmail.com",
        phone="+91 7339191640",
        location="Tamil Nadu, India",
        instagram_url="https://www.instagram.com/cozitzasick_/",
        linkedin_url="https://www.linkedin.com/in/mohamed-asick-a-54580a257",
        github_url="https://github.com/mohamedasick87",
        resume_file="asick resume.pdf",
    )

    # Education
    Education.objects.bulk_create([
        Education(label="Current Degree", description="Pursuing B.E. in Computer Science and Engineering at Kings College of Engineering, CGPA: 7.73", order=1),
        Education(label="12th Grade", description="Scored 82.3% at St. Marcina's Hr. Sec. School", order=2),
        Education(label="10th Grade", description="Scored 75% at St. Marcina's Hr. Sec. School", order=3),
    ])

    # Skills
    Skill.objects.bulk_create([
        Skill(name="HTML", image_filename="html image.png", order=1),
        Skill(name="CSS", image_filename="css image.png", order=2),
        Skill(name="JavaScript", image_filename="js image.png", order=3),
        Skill(name="Python", image_filename="python imges.png", order=4),
        Skill(name="Power BI", image_filename="power bi image.png", order=5),
        Skill(name="MS Office", image_filename="msoffice.jpg", order=6),
        Skill(name="GitHub", image_filename="github image.jpg", order=7),
        Skill(name="C++", image_filename="c++.jpg", order=8),
    ])

    # Projects
    Project.objects.bulk_create([
        Project(
            title="AI-Powered Paper Evaluation System using Django and OCR",
            icon_class="fas fa-brain",
            tech_stack="Python · Django · OCR",
            bullet_1="Developed an AI-powered paper evaluation system using Django to automate the assessment of handwritten answer sheets.",
            bullet_2="Integrated OCR technology to extract student responses from scanned papers.",
            bullet_3="Compared extracted answers with predefined answer keys to improve grading speed and accuracy.",
            order=1,
        ),
        Project(
            title="WhatsApp-Based Emotional Distress Detection & Monitoring System",
            icon_class="fab fa-whatsapp",
            tech_stack="Python · Flask · Twilio · OpenAI · SQLite",
            bullet_1="Built a WhatsApp-based emotional monitoring system using Python (Flask) and Twilio API where users express feelings conversationally.",
            bullet_2="Stored user messages in SQLite and performed AI-powered emotional analysis using OpenAI.",
            bullet_3="Developed a secure admin dashboard with session authentication to monitor flagged users and view AI-generated emotional risk summaries.",
            order=2,
        ),
        Project(
            title="Restaurant Billing System",
            icon_class="fas fa-utensils",
            tech_stack="Python · Tkinter",
            bullet_1="Developed a restaurant billing system using Python and Tkinter for efficient order management and billing.",
            bullet_2="Designed the system to be scalable, accommodating the specific needs of different restaurant types.",
            bullet_3="Facilitated both waiter and manager operations, improving overall restaurant efficiency.",
            github_url="https://github.com/mohamedasick87/Kings_Restraurant",
            order=3,
        ),
        Project(
            title="Email Sending Application",
            icon_class="fas fa-envelope",
            tech_stack="Python · SMTP",
            bullet_1="Created a Python-based email sending application allowing users to send emails to multiple recipients across Gmail, Yahoo Mail, and Outlook.",
            bullet_2="Designed a user-friendly interface for easy composition and attachment of emails.",
            bullet_3="Collaborated effectively with team members, ensuring timely completion of project milestones.",
            order=4,
        ),
    ])


def unseed_data(apps, schema_editor):
    apps.get_model('portfolio', 'Profile').objects.all().delete()
    apps.get_model('portfolio', 'Education').objects.all().delete()
    apps.get_model('portfolio', 'Skill').objects.all().delete()
    apps.get_model('portfolio', 'Project').objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_data, unseed_data),
    ]
