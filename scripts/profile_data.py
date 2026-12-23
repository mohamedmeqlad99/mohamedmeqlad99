"""Everything the SVGs say about me lives here. Edit, then run:

    python3 scripts/build_art.py     # hero, about, journey, universe, footer
    python3 scripts/build_live.py    # stats, project cards, latest posts (needs GITHUB_TOKEN)
"""

LOGIN = "mohamedmeqlad99"
FIRST, LAST = "MOHAMED", "MEQLAD"
ROLE_LINE = "DATA ENGINEER  ·  CAIRO, EGYPT"
STATUS = "Open to data engineering roles · remote or relocation"

TAGLINES = [
    "building reliable data pipelines",
    "python · sql · spark · airflow",
    "from messy sources to trusted tables",
    "databricks and azure data platforms",
    "writing Interview Diaries on Medium",
]

# neofetch-style card in the "about" terminal (keep values under ~28 characters)
NEOFETCH = [
    ("Role", "Data Engineer, BI roots"),
    ("Base", "Cairo, Egypt"),
    ("Uptime", "in data since 2022"),
    ("Kernel", "Python · SQL · Bash"),
    ("Engines", "Spark · Kafka · Polars"),
    ("Scheduler", "Airflow · Data Factory"),
    ("Platform", "Databricks · Synapse"),
    ("Storage", "S3 · MinIO · Iceberg · Delta"),
    ("Warehouse", "Snowflake · PostgreSQL"),
    ("BI", "Power BI · DAX · Streamlit"),
    ("Education", "B.Sc. CS, Zagazig Univ."),
    ("Languages", "Arabic · English"),
]

NOW = [
    "open to data engineering roles, remote or relocation",
    "writing Interview Diaries, a Medium series on DE interview questions",
    "going deeper on Azure: Data Factory, Databricks and Synapse",
]

CERTS = [
    "CDMP", "Databricks-DE-Associate", "PL-300-Power-BI",
    "DP-203-Azure-DE", "IBM-Data-Engineering", "DataCamp-DE-Associate",
]

CONTACT = [
    ("linkedin", "linkedin.com/in/mohamedmeqlad"),
    ("medium", "medium.com/@mohamedmeqlad9"),
    ("x", "x.com/mohamedmeqlad99"),
]

JOURNEY = [
    {"when": "2022", "org": "PwC", "role": "BI Intern",
     "lines": ["Telecom retention dashboard", "manual reporting -50%"], "color": "#f59e0b"},
    {"when": "2023", "org": "The Certain Way", "role": "Data Analyst",
     "lines": ["Course demand forecasts", "+15% accuracy · 8 dashboards"], "color": "#f472b6"},
    {"when": "2024-25", "org": "BIOZ", "role": "Data Engineer",
     "lines": ["Airflow + Spark into an S3 lake", "50+ sources · -35% run time"], "color": "#a78bfa"},
    {"when": "2025-26", "org": "Freelance", "role": "Data Engineer & BI Dev",
     "lines": ["ERP analytics, 5-branch retailer", "fintech dashboards ~30% faster"], "color": "#60a5fa"},
    {"when": "NEXT", "org": "Your team?", "role": "Data Engineer",
     "lines": ["open to new roles", "remote or relocation"], "color": "#4ade80"},
]

# tech "solar system": core + three orbits
CORE = ("SQL", "PYTHON")
ORBITS = [
    [("Spark", "#f97316"), ("Airflow", "#22d3ee"), ("Databricks", "#ef4444"), ("Kafka", "#e5e7eb")],
    [("Data Factory", "#3b82f6"), ("Synapse", "#38bdf8"), ("Power BI", "#facc15"),
     ("Docker", "#0ea5e9"), ("Polars", "#2dd4bf"), ("dbt", "#fb7185")],
    [("Iceberg", "#93c5fd"), ("Delta Lake", "#06b6d4"), ("MinIO", "#e11d48"), ("Trino", "#d946ef"),
     ("Snowflake", "#7dd3fc"), ("PostgreSQL", "#6366f1"), ("Streamlit", "#f87171"), ("Bash", "#84cc16")],
]
ORBIT_NAMES = ("processing + orchestration", "cloud, BI + tooling", "storage + serving")

# project cards (stars, forks and language are fetched live by build_live.py)
FEATURED = [
    {"repo": "data-lakehouse", "title": "Local Data Lakehouse",
     "desc": "Spark builds bronze, silver and gold Apache Iceberg tables on MinIO. "
             "Trino serves SQL; Streamlit shows metrics, quality checks and snapshots.",
     "tags": ["Spark", "Iceberg", "MinIO", "Trino", "Streamlit"], "color": "#a78bfa"},
    {"repo": "charity_data_engineering_project", "title": "Charity Data Pipeline",
     "desc": "Medallion pipeline on Azure for donations, campaigns and volunteers: "
             "Airflow, then Data Factory, a Synapse star schema and Power BI.",
     "tags": ["Data Factory", "Databricks", "Synapse", "Power BI"], "color": "#f472b6"},
    {"repo": "NYC-Taxi-data-engineering-project", "title": "NYC Taxi on Synapse",
     "desc": "Yellow, green and for-hire trips through Azure Synapse: Spark from bronze "
             "to silver, serverless SQL and CETAS for gold, Power BI on top.",
     "tags": ["Synapse", "Spark", "Serverless SQL", "Power BI"], "color": "#facc15"},
    {"repo": "student_performance_datapipeline", "title": "Student Performance ETL",
     "desc": "Airflow 3 DAGs, using assets and DAG versioning, run Spark jobs over "
             "student and course data and feed a Streamlit dashboard.",
     "tags": ["Airflow 3", "Spark", "Streamlit"], "color": "#22d3ee"},
    {"repo": "-Real-Time-IoT-Pipeline", "title": "Real-Time IoT Pipeline",
     "desc": "Simulated sensor events stream through Kafka into Spark. Airflow "
             "orchestrates the run and backs the results up to PostgreSQL.",
     "tags": ["Kafka", "Spark", "Airflow", "PostgreSQL"], "color": "#4ade80"},
    {"repo": "cutomer_analytics_pipeline", "title": "Customer Analytics Pipeline",
     "desc": "Airflow in Docker loads synthetic customer data into Snowflake, "
             "then Python charts it with Matplotlib, Seaborn and Plotly.",
     "tags": ["Airflow", "Snowflake", "Docker", "Plotly"], "color": "#60a5fa"},
]

MEDIUM_FEED = "https://medium.com/feed/@mohamedmeqlad9"
