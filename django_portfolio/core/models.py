from django.db import models

class Profile(models.Model):
    full_name = models.CharField(max_length=150, default="Abdurrahman Assegaf")
    alias_name = models.CharField(max_length=100, default="Aman Segavo")
    headline = models.CharField(max_length=255, default="Data Scientist | AI & Neuro-Symbolic Researcher | Full-Stack & Python Developer")
    bio = models.TextField()
    location = models.CharField(max_length=150, default="Palembang, Sumatera Selatan, Indonesia")
    email = models.EmailField(default="amanshop328@gmail.com")
    phone = models.CharField(max_length=50, default="+62 896-5447-1125")
    linkedin_url = models.URLField(default="https://www.linkedin.com/in/abdurrahman-assegaf-bba50834a/")
    github_url = models.URLField(default="https://github.com/AmanSegavo")
    kaggle_url = models.URLField(default="https://www.kaggle.com/amansegavo")
    jobstreet_url = models.URLField(default="https://id.jobstreet.com/id/profiles/abdurrahman-assegaf-pnYxbfLKbY")
    is_available_for_hire = models.BooleanField(default=True)

    def __str__(self):
        return self.full_name

class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('ai_ds', 'AI, Data Science & Machine Learning'),
        ('web_dev', 'Web & Software Development'),
        ('it_support', 'IT Support, Systems & Networking'),
        ('tools', 'Tools & Platforms'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    proficiency = models.IntegerField(default=90, help_text="Persentase 1-100")
    highlight = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', '-proficiency']

    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('ai_research', 'AI & Neuro-Symbolic Research'),
        ('data_science', 'Data Science & Big Data Analytics'),
        ('full_stack', 'Full-Stack Web Application'),
        ('it_systems', 'IT Systems & Tooling'),
    ]
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    summary = models.TextField()
    details = models.TextField(blank=True)
    tech_stack = models.CharField(max_length=255, help_text="Misal: Python, Streamlit, DSL, Scikit-Learn")
    github_url = models.URLField(blank=True, null=True)
    kaggle_url = models.URLField(blank=True, null=True)
    live_demo_url = models.URLField(blank=True, null=True)
    featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

class Certification(models.Model):
    title = models.CharField(max_length=255)
    issuer = models.CharField(max_length=150)
    issue_date = models.CharField(max_length=50)
    credential_id = models.CharField(max_length=100, blank=True, null=True)
    credential_url = models.URLField(blank=True, null=True)
    file_path = models.CharField(max_length=255, blank=True, null=True, help_text="Nama file di folder sertifikat")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.title} - {self.issuer}"

class Experience(models.Model):
    job_title = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    location = models.CharField(max_length=100, default="Palembang, Indonesia")
    start_period = models.CharField(max_length=50)
    end_period = models.CharField(max_length=50)
    is_current = models.BooleanField(default=False)
    description = models.TextField()
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def __str__(self):
        return f"{self.job_title} at {self.company}"

class Education(models.Model):
    degree = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    location = models.CharField(max_length=100, default="Palembang, Indonesia")
    period = models.CharField(max_length=50)
    key_coursework = models.TextField()
    gpa_info = models.CharField(max_length=100, blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def __str__(self):
        return f"{self.degree} - {self.institution}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"