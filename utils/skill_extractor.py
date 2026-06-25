skills_db = [
    "Python","Java","JavaScript","TypeScript",
    "React","NodeJS","AWS","Docker",
    "Kubernetes","SQL","PostgreSQL",
    "Redis","Flask","Django",
    "FastAPI","Terraform","Jenkins",
    "Machine Learning","Deep Learning",
    "TensorFlow","Power BI","Tableau",
    "Accounting","GST","Auditing",
    "Recruitment","Payroll","SEO",
    "Google Ads","Teaching","Curriculum"
]

def extract_skills(text):

    found_skills = []

    for skill in skills_db:

        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills