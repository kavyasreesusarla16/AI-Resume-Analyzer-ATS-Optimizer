import re


# ==========================================
# MULTI-DOMAIN SKILLS DATABASE
# ==========================================

SKILLS = {

    # ==========================================
    # SOFTWARE DEVELOPMENT & IT
    # ==========================================

    "Python": ["python"],
    "Java": ["java"],
    "C": ["c"],
    "C++": ["c++", "cpp"],
    "C#": ["c#", "csharp"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript", "ts"],
    "PHP": ["php"],
    "Ruby": ["ruby"],
    "Go": ["golang", "go"],
    "Rust": ["rust"],
    "Kotlin": ["kotlin"],
    "Swift": ["swift"],

    "HTML": ["html"],
    "CSS": ["css"],
    "Bootstrap": ["bootstrap"],
    "Tailwind CSS": ["tailwind css", "tailwind"],

    "React": ["react", "react.js"],
    "Angular": ["angular"],
    "Vue.js": ["vue", "vue.js"],
    "Next.js": ["next.js", "nextjs"],

    "Node.js": ["node.js", "nodejs"],
    "Express.js": ["express", "express.js"],
    "Flask": ["flask"],
    "Django": ["django"],
    "FastAPI": ["fastapi"],
    "Spring Boot": ["spring boot"],

    # ==========================================
    # DATABASES
    # ==========================================

    "SQL": ["sql"],
    "MySQL": ["mysql"],
    "PostgreSQL": ["postgresql", "postgres"],
    "SQLite": ["sqlite"],
    "MongoDB": ["mongodb", "mongo db"],
    "Oracle": ["oracle database"],
    "Redis": ["redis"],
    "Firebase": ["firebase"],
    "Supabase": ["supabase"],
    "Microsoft SQL Server": ["sql server", "microsoft sql server"],

    # ==========================================
    # AI, ML & DATA SCIENCE
    # ==========================================

    "Machine Learning": ["machine learning"],
    "Deep Learning": ["deep learning"],
    "Artificial Intelligence": ["artificial intelligence"],
    "Data Science": ["data science"],
    "Data Analysis": ["data analysis", "data analytics"],
    "NLP": ["natural language processing", "nlp"],
    "Computer Vision": ["computer vision"],
    "Generative AI": ["generative ai", "gen ai"],
    "LLM": [
        "large language model",
        "large language models",
        "llm",
        "llms"
    ],
    "Prompt Engineering": ["prompt engineering"],

    "NumPy": ["numpy"],
    "Pandas": ["pandas"],
    "Matplotlib": ["matplotlib"],
    "Seaborn": ["seaborn"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "Keras": ["keras"],
    "PyTorch": ["pytorch"],
    "OpenCV": ["opencv"],
    "Streamlit": ["streamlit"],

    "Statistics": ["statistics", "statistical analysis"],
    "Data Visualization": ["data visualization"],

    # ==========================================
    # BUSINESS INTELLIGENCE
    # ==========================================

    "Power BI": ["power bi", "powerbi"],
    "Tableau": ["tableau"],
    "Excel": ["excel", "microsoft excel"],
    "Google Sheets": ["google sheets"],
    "Looker": ["looker"],

    # ==========================================
    # CLOUD & DEVOPS
    # ==========================================

    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure", "microsoft azure"],
    "Google Cloud": ["google cloud", "gcp"],

    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "Jenkins": ["jenkins"],
    "Terraform": ["terraform"],
    "CI/CD": ["ci/cd", "continuous integration", "continuous deployment"],

    # ==========================================
    # DEVELOPMENT TOOLS
    # ==========================================

    "Git": ["git"],
    "GitHub": ["github"],
    "GitLab": ["gitlab"],
    "Postman": ["postman"],
    "Jira": ["jira"],
    "Swagger": ["swagger"],

    "REST API": ["rest api", "restful api"],
    "GraphQL": ["graphql"],
    "JSON": ["json"],
    "Microservices": ["microservices"],

    "Linux": ["linux"],
    "Android": ["android"],
    "Flutter": ["flutter"],
    "React Native": ["react native"],

    # ==========================================
    # COMPUTER SCIENCE FUNDAMENTALS
    # ==========================================

    "Data Structures": ["data structures"],
    "Algorithms": ["algorithms"],
    "OOP": [
        "object oriented programming",
        "object-oriented programming",
        "oop"
    ],
    "DBMS": [
        "database management system",
        "dbms"
    ],
    "Operating Systems": ["operating systems"],
    "Computer Networks": ["computer networks"],
    "System Design": ["system design"],

    # ==========================================
    # TESTING & CYBERSECURITY
    # ==========================================

    "PyTest": ["pytest"],
    "Selenium": ["selenium"],
    "JUnit": ["junit"],
    "Manual Testing": ["manual testing"],
    "Automation Testing": ["automation testing"],
    "Cybersecurity": ["cybersecurity"],
    "Network Security": ["network security"],
    "Ethical Hacking": ["ethical hacking"],
    "Penetration Testing": ["penetration testing"],

    # ==========================================
    # BIG DATA & AI TOOLS
    # ==========================================

    "Hadoop": ["hadoop"],
    "Apache Spark": ["apache spark"],
    "Kafka": ["kafka"],

    "OpenAI API": ["openai api"],
    "LangChain": ["langchain"],
    "LlamaIndex": ["llamaindex"],
    "Hugging Face": ["hugging face"],
    "Pinecone": ["pinecone"],
    "RAG": [
        "retrieval augmented generation",
        "retrieval-augmented generation",
        "rag"
    ],

    # ==========================================
    # ACCOUNTING & FINANCE
    # ==========================================

    "Accounting": ["accounting"],
    "Financial Accounting": ["financial accounting"],
    "Management Accounting": ["management accounting"],
    "Bookkeeping": ["bookkeeping"],
    "Accounts Payable": ["accounts payable"],
    "Accounts Receivable": ["accounts receivable"],
    "Bank Reconciliation": ["bank reconciliation"],
    "Financial Reporting": ["financial reporting"],
    "Financial Analysis": ["financial analysis"],
    "Budgeting": ["budgeting"],
    "Forecasting": ["forecasting"],
    "Taxation": ["taxation", "tax"],
    "GST": ["gst", "goods and services tax"],
    "Auditing": ["auditing", "audit"],
    "Cost Accounting": ["cost accounting"],
    "Payroll": ["payroll"],

    "Tally": ["tally", "tally prime"],
    "QuickBooks": ["quickbooks"],
    "SAP": ["sap"],
    "Oracle Financials": ["oracle financials"],

    # ==========================================
    # HUMAN RESOURCES
    # ==========================================

    "Recruitment": ["recruitment", "hiring"],
    "Talent Acquisition": ["talent acquisition"],
    "Employee Relations": ["employee relations"],
    "HR Operations": ["hr operations"],
    "Performance Management": ["performance management"],
    "Onboarding": ["onboarding"],
    "Payroll Management": ["payroll management"],
    "HR Analytics": ["hr analytics"],
    "HRIS": ["hris"],
    "Workday": ["workday"],
    "SAP SuccessFactors": ["sap successfactors"],
    "Labor Laws": ["labor laws", "labour laws"],

    # ==========================================
    # MARKETING
    # ==========================================

    "Digital Marketing": ["digital marketing"],
    "SEO": ["seo", "search engine optimization"],
    "SEM": ["sem", "search engine marketing"],
    "Content Marketing": ["content marketing"],
    "Social Media Marketing": ["social media marketing"],
    "Email Marketing": ["email marketing"],
    "Google Ads": ["google ads", "google adwords"],
    "Google Analytics": ["google analytics"],
    "Brand Management": ["brand management"],
    "Market Research": ["market research"],
    "Campaign Management": ["campaign management"],
    "Copywriting": ["copywriting"],

    # ==========================================
    # SALES & BUSINESS
    # ==========================================

    "Sales": ["sales"],
    "Business Development": ["business development"],
    "Lead Generation": ["lead generation"],
    "Customer Relationship Management": [
        "customer relationship management",
        "crm"
    ],
    "Negotiation": ["negotiation"],
    "Salesforce": ["salesforce"],
    "HubSpot": ["hubspot"],
    "Customer Service": ["customer service"],
    "Client Management": ["client management"],

    # ==========================================
    # PROJECT & OPERATIONS MANAGEMENT
    # ==========================================

    "Project Management": ["project management"],
    "Agile": ["agile"],
    "Scrum": ["scrum"],
    "Kanban": ["kanban"],
    "Risk Management": ["risk management"],
    "Stakeholder Management": ["stakeholder management"],
    "Business Analysis": ["business analysis"],
    "Process Improvement": ["process improvement"],
    "Operations Management": ["operations management"],
    "Strategic Planning": ["strategic planning"],

    # ==========================================
    # SUPPLY CHAIN & LOGISTICS
    # ==========================================

    "Supply Chain Management": ["supply chain management"],
    "Logistics": ["logistics"],
    "Inventory Management": ["inventory management"],
    "Procurement": ["procurement"],
    "Vendor Management": ["vendor management"],
    "Demand Planning": ["demand planning"],
    "Warehouse Management": ["warehouse management"],

    # ==========================================
    # HEALTHCARE
    # ==========================================

    "Patient Care": ["patient care"],
    "Clinical Research": ["clinical research"],
    "Medical Coding": ["medical coding"],
    "Medical Billing": ["medical billing"],
    "Electronic Health Records": [
        "electronic health records",
        "ehr"
    ],
    "Healthcare Management": ["healthcare management"],
    "Pharmacology": ["pharmacology"],
    "Nursing": ["nursing"],

    # ==========================================
    # ENGINEERING
    # ==========================================

    "AutoCAD": ["autocad"],
    "SolidWorks": ["solidworks"],
    "CATIA": ["catia"],
    "MATLAB": ["matlab"],
    "PLC": ["plc"],
    "Embedded Systems": ["embedded systems"],
    "VLSI": ["vlsi"],
    "Circuit Design": ["circuit design"],

    "Civil Engineering": ["civil engineering"],
    "Structural Analysis": ["structural analysis"],
    "Construction Management": ["construction management"],
    "Surveying": ["surveying"],

    "Mechanical Engineering": ["mechanical engineering"],
    "Thermodynamics": ["thermodynamics"],
    "Manufacturing": ["manufacturing"],
    "CAD": ["cad", "computer aided design"],

    "Electrical Engineering": ["electrical engineering"],
    "Power Systems": ["power systems"],
    "Control Systems": ["control systems"],

    # ==========================================
    # DESIGN & CREATIVE
    # ==========================================

    "UI/UX Design": ["ui/ux", "ui ux", "ux design"],
    "Figma": ["figma"],
    "Adobe Photoshop": ["photoshop", "adobe photoshop"],
    "Adobe Illustrator": ["illustrator", "adobe illustrator"],
    "Canva": ["canva"],
    "Graphic Design": ["graphic design"],
    "Video Editing": ["video editing"],
    "Adobe Premiere Pro": ["premiere pro", "adobe premiere"],

    # ==========================================
    # EDUCATION
    # ==========================================

    "Teaching": ["teaching"],
    "Curriculum Development": ["curriculum development"],
    "Lesson Planning": ["lesson planning"],
    "Student Assessment": ["student assessment"],
    "Classroom Management": ["classroom management"],

    # ==========================================
    # LEGAL
    # ==========================================

    "Legal Research": ["legal research"],
    "Contract Management": ["contract management"],
    "Legal Drafting": ["legal drafting"],
    "Corporate Law": ["corporate law"],
    "Compliance": ["compliance"],

    # ==========================================
    # HOSPITALITY
    # ==========================================

    "Hotel Management": ["hotel management"],
    "Front Office": ["front office"],
    "Food and Beverage": ["food and beverage"],
    "Housekeeping": ["housekeeping"],
    "Guest Relations": ["guest relations"],

    # ==========================================
    # COMMON PROFESSIONAL SKILLS
    # ==========================================

    "Communication": ["communication", "communication skills"],
    "Leadership": ["leadership"],
    "Teamwork": ["teamwork", "team work"],
    "Problem Solving": ["problem solving", "problem-solving"],
    "Time Management": ["time management"],
    "Critical Thinking": ["critical thinking"],
    "Decision Making": ["decision making", "decision-making"],
    "Adaptability": ["adaptability"],
    "Presentation Skills": ["presentation skills"],
}


def find_skills(text):
    """
    Finds skills in the given text across multiple professions.
    Supports aliases and avoids incorrect partial matches.
    """

    text = text.lower()

    found_skills = []

    for skill, aliases in SKILLS.items():

        for alias in aliases:

            pattern = (
                r"(?<!\w)"
                + re.escape(alias.lower())
                + r"(?!\w)"
            )

            if re.search(pattern, text):
                found_skills.append(skill)
                break

    return found_skills