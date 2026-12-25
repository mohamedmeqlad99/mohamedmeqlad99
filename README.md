<!--
  Everything visual here is an animated SVG in assets/.
  Static panels: python3 scripts/build_art.py (text lives in scripts/profile_data.py)
  Live panels (stats, project cards, latest posts): .github/workflows/refresh.yml, daily
-->

<p align="center"><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/hero-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/hero-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero.svg#still">
  <img src="assets/hero.svg" width="100%" alt="Mohamed Meqlad, data engineer in Cairo, Egypt. A spiral galaxy turns slowly next to the name while a terminal line types: building reliable data pipelines; python, sql, spark, airflow; from messy sources to trusted tables; databricks and azure data platforms; writing Interview Diaries on Medium. Status: open to data engineering roles, remote or relocation.">
</picture></p>

<p align="center">
  <a href="https://my-personal-webiste-mohamedmeqlad99s-projects.vercel.app"><img src="https://img.shields.io/badge/Portfolio-visit_my_site-4ade80?style=for-the-badge&labelColor=160b3f" alt="Portfolio website"></a>
  <a href="https://www.linkedin.com/in/mohamedmeqlad/"><img src="https://img.shields.io/badge/LinkedIn-mohamedmeqlad-a78bfa?style=for-the-badge&labelColor=160b3f" alt="LinkedIn: mohamedmeqlad"></a>
  <a href="https://medium.com/@mohamedmeqlad9"><img src="https://img.shields.io/badge/Medium-%40mohamedmeqlad9-f472b6?style=for-the-badge&labelColor=160b3f" alt="Medium: @mohamedmeqlad9"></a>
  <a href="https://x.com/mohamedmeqlad99"><img src="https://img.shields.io/badge/X-%40mohamedmeqlad99-67e8f9?style=for-the-badge&labelColor=160b3f" alt="X: @mohamedmeqlad99"></a>
  <a href="mailto:mohamedmeqlad9@gmail.com"><img src="https://img.shields.io/badge/Email-say_hello-fcd34d?style=for-the-badge&labelColor=160b3f" alt="Email me"></a>
</p>

I'm Mohamed, a data engineer from Cairo. I build batch pipelines with Python, SQL, Spark and Airflow, land the data in lakes and warehouses, and model it so analysts can use it without asking me what a column means.

I came into data through BI. My first projects were Power BI dashboards, at PwC and then at an online-course company, and most of my pipelines still end in a dashboard.

Right now I'm looking for my next data engineering role, remote or with relocation, and I'm writing *Interview Diaries*, a Medium series about the questions I get asked in data engineering interviews.

### 🪐 About me

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/about-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/about-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/about.svg#still">
  <img src="assets/about.svg" width="100%" alt="A terminal window. neofetch prints: Role, Data Engineer with BI roots. Base, Cairo, Egypt. Uptime, in data since 2022. Kernel, Python, SQL and Bash. Engines, Spark, Kafka and Polars. Scheduler, Airflow and Data Factory. Platform, Databricks and Synapse. Storage, S3, MinIO, Iceberg and Delta. Warehouse, Snowflake and PostgreSQL. BI, Power BI, DAX and Streamlit. Education, B.Sc. Computer Science, Zagazig University. Languages, Arabic and English. cat now.md prints: open to data engineering roles, remote or relocation; writing Interview Diaries on Medium; going deeper on Azure Data Factory, Databricks and Synapse. ls certs lists six certifications, and cat contact.txt lists LinkedIn, Medium and X.">
</picture></p>

### 🚀 Career trajectory

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/journey-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/journey-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/journey.svg#still">
  <img src="assets/journey.svg" width="100%" alt="A rocket flies between five planets. 2022, PwC, BI intern: telecom retention dashboard, manual reporting cut by half. 2023, The Certain Way, data analyst: course demand forecasts, 15% better accuracy, 8 dashboards. 2024 to 2025, BIOZ, data engineer: Airflow and Spark into an S3 lake, 50+ sources, 35% less run time. 2025 to 2026, freelance data engineer and BI developer: ERP analytics for a 5-branch retailer, fintech dashboards about 30% faster. Next: your team?">
</picture></p>

<details>
<summary><b>The details, with numbers</b></summary>
<br>

**Freelance Data Engineer and BI Developer** · Jul 2025 to Dec 2026

- Built an analytics platform on top of a 5-branch electronics retailer's custom ERP. I extracted and cleaned sales, inventory and purchasing data with Python and SQL, modeled it into a star schema, and delivered Power BI dashboards for sales, stock levels and product performance.
- Reworked the data models and SQL behind a payments fintech's dashboards and added KPI views for transactions and customer activity. Refreshes got about 30% faster for the 20 or so people who use them.

**Data Engineer, BIOZ** (AI for research) · Jan 2024 to Jun 2025

- Designed and maintained Python, Airflow and Spark pipelines that pulled data from 50+ research sources, mostly PDFs, into an S3 data lake at 1 to 3 GB a day.
- Built data models for the research and analysis teams that cut report preparation time by 40%.
- Added data quality checks and validation rules across the pipelines, which brought data errors down by 30%.
- Tuned pipeline and storage performance: average processing time went down by 35%.

**Data Analyst, The Certain Way** (online courses) · Sep 2023 to Dec 2023

- Forecast demand per course category and improved forecast accuracy by 15%.
- Went through 50K+ sales records in Python and SQL to find the top courses and regions. That work fed a sales strategy change that lifted conversions by about 10%.
- Built 8 interactive Power BI dashboards that gave management a live view of sales.

**Business Intelligence Intern, PwC** · May 2022 to Aug 2022

- Built a Power BI retention dashboard for a telecom client's retention team and cut their manual reporting time by about half.
- Defined and visualized 10+ retention KPIs, including churn rate, termination reasons and win-back rate, with the client's retention manager.

</details>

### 🌌 Tech universe

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/universe-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/universe-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/universe.svg#still">
  <img src="assets/universe.svg" width="100%" alt="My stack as a solar system. SQL and Python are the sun. Inner orbit, processing and orchestration: Spark, Airflow, Databricks, Kafka. Middle orbit, cloud, BI and tooling: Data Factory, Synapse, Power BI, Docker, Polars, dbt. Outer orbit, storage and serving: Iceberg, Delta Lake, MinIO, Trino, Snowflake, PostgreSQL, Streamlit, Bash.">
</picture></p>

<details>
<summary><b>The full list</b></summary>
<br>

| Area | Tools |
| --- | --- |
| Languages | Python, SQL, Bash |
| Processing | Apache Spark, Apache Kafka, Polars, Databricks |
| Orchestration and containers | Apache Airflow, Azure Data Factory, Docker |
| Azure | Data Factory, Synapse Analytics, Databricks, Blob Storage and Data Lake Storage |
| Lakes and table formats | S3, MinIO, Apache Iceberg, Delta Lake, Unity Catalog |
| Warehouses and query engines | Snowflake, Azure Synapse, PostgreSQL, Trino |
| Data management | ETL and ELT, star schemas, data warehousing, medallion lakehouses, data quality checks, data governance |
| BI and visualization | Power BI, DAX, Streamlit, Plotly, Matplotlib |

</details>

### 🛰️ Featured projects

<p align="center">
  <a href="https://github.com/mohamedmeqlad99?tab=repositories"><picture><source media="(min-width: 801px)" srcset="assets/blank.svg"><img src="assets/projects-small.svg" width="100%" alt="Featured projects: Local Data Lakehouse, Charity Data Pipeline, NYC Taxi on Synapse, Student Performance ETL, Real-Time IoT Pipeline and Customer Analytics Pipeline."></picture></a>
  <a href="https://github.com/mohamedmeqlad99/data-lakehouse"><picture><source media="(max-width: 800px)" srcset="assets/blank.svg"><img src="assets/projects/data-lakehouse.svg" width="49%" alt="Local Data Lakehouse: Spark builds bronze, silver and gold Apache Iceberg tables on MinIO; Trino serves SQL; Streamlit shows metrics, quality checks and snapshots."></picture></a>
  <a href="https://github.com/mohamedmeqlad99/charity_data_engineering_project"><picture><source media="(max-width: 800px)" srcset="assets/blank.svg"><img src="assets/projects/charity_data_engineering_project.svg" width="49%" alt="Charity Data Pipeline: a medallion pipeline on Azure for donations, campaigns and volunteers, with Airflow, then Data Factory, a Synapse star schema and Power BI."></picture></a>
  <a href="https://github.com/mohamedmeqlad99/NYC-Taxi-data-engineering-project"><picture><source media="(max-width: 800px)" srcset="assets/blank.svg"><img src="assets/projects/nyc-taxi-data-engineering-project.svg" width="49%" alt="NYC Taxi on Synapse: Spark from bronze to silver, serverless SQL and CETAS for gold, Power BI on top."></picture></a>
  <a href="https://github.com/mohamedmeqlad99/student_performance_datapipeline"><picture><source media="(max-width: 800px)" srcset="assets/blank.svg"><img src="assets/projects/student_performance_datapipeline.svg" width="49%" alt="Student Performance ETL: Airflow 3 DAGs with assets and DAG versioning run Spark jobs and feed a Streamlit dashboard."></picture></a>
  <a href="https://github.com/mohamedmeqlad99/-Real-Time-IoT-Pipeline"><picture><source media="(max-width: 800px)" srcset="assets/blank.svg"><img src="assets/projects/real-time-iot-pipeline.svg" width="49%" alt="Real-Time IoT Pipeline: simulated sensor events stream through Kafka into Spark; Airflow orchestrates the run and backs results up to PostgreSQL."></picture></a>
  <a href="https://github.com/mohamedmeqlad99/cutomer_analytics_pipeline"><picture><source media="(max-width: 800px)" srcset="assets/blank.svg"><img src="assets/projects/cutomer_analytics_pipeline.svg" width="49%" alt="Customer Analytics Pipeline: Airflow in Docker loads synthetic customer data into Snowflake, then Python charts it."></picture></a>
</p>

<details>
<summary><b>More from the archive</b></summary>
<br>

- [Tokyo Olympics on Azure](https://github.com/mohamedmeqlad99/Tokyo_olympic_data-_analysis): Data Factory, Databricks, Synapse and Power BI over the Tokyo Olympics data.
- [COVID-19 reporting pipeline](https://github.com/mohamedmeqlad99/covid_19_data_pipeline): Data Factory pipelines and data flows plus a Databricks notebook, landing in Azure SQL for Power BI. I built it while following a Udemy course on ADF.
- [Airflow retail pipeline](https://github.com/mohamedmeqlad99/airflow_customers_data_pipeline): synthetic customers, stores and transactions loaded into PostgreSQL, with the run's metrics emailed at the end.
- [AquaGrow API](https://github.com/mohamedmeqlad99/aqua_grow_api): a Flask API that recommends irrigation for five crops from live weather data and an ML model.
- SQL practice: [DataLemur solutions](https://github.com/mohamedmeqlad99/data_lamuer), [StrataScratch](https://github.com/mohamedmeqlad99/stratascratch_sql) and [LeetCode](https://github.com/mohamedmeqlad99/leet-code).

</details>

### 🎓 Certifications and education

<p>
  <img src="https://img.shields.io/badge/CDMP-Certified_Data_Management_Professional-a78bfa?style=flat-square&labelColor=160b3f" alt="Certified Data Management Professional (CDMP)">
  <img src="https://img.shields.io/badge/Databricks-Data_Engineer_Associate-f87171?style=flat-square&labelColor=160b3f" alt="Databricks Certified Data Engineer Associate">
  <img src="https://img.shields.io/badge/Microsoft_PL--300-Power_BI_Data_Analyst_Associate-facc15?style=flat-square&labelColor=160b3f" alt="Microsoft Certified: Power BI Data Analyst Associate (PL-300)">
  <img src="https://img.shields.io/badge/Coursera-DP--203_Azure_Data_Engineering_Specialization-60a5fa?style=flat-square&labelColor=160b3f" alt="Microsoft Azure Data Engineering Associate (DP-203) Specialization, Coursera">
  <img src="https://img.shields.io/badge/IBM-Data_Engineering_Professional_Certificate-67e8f9?style=flat-square&labelColor=160b3f" alt="IBM Data Engineering Professional Certificate">
  <img src="https://img.shields.io/badge/DataCamp-Data_Engineer_Associate-4ade80?style=flat-square&labelColor=160b3f" alt="DataCamp Data Engineer Associate">
</p>

B.Sc. in Computer Science from Zagazig University (2020 to 2024). I speak Arabic natively and English at a professional level.

### 🔭 GitHub observatory

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/observatory-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/observatory-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/observatory.svg#still">
  <img src="assets/observatory.svg" width="100%" alt="My last year on GitHub drawn as a spiral galaxy, one star per day, brighter for busier days, next to my public GitHub stats. Redrawn every day.">
</picture></p>

<sub>Redrawn every morning by a GitHub Action from public data: every star in the spiral is one day of the last year.</sub>

### ✍️ Latest writing

<!-- MEDIUM:START -->
- [Interview Diaries #1: The Data Engineering Questions I Keep Getting Asked](https://medium.com/@mohamedmeqlad9/interview-diaries-1-the-data-engineering-questions-i-keep-getting-asked-21cc54b56463) <sub>· Dec 2026</sub>
- [Lake house vs Delta Lake vs Delta Table: What’s Really the Difference?](https://medium.com/@mohamedmeqlad9/lake-house-vs-delta-lake-vs-delta-table-whats-really-the-difference-cc2999c677dc) <sub>· Jun 2025</sub>
- [How I Take Notes as a Data Engineer: My System for Organizing Knowledge](https://medium.com/@mohamedmeqlad9/how-i-take-notes-as-a-data-engineer-my-system-for-organizing-knowledge-f3fab625ce70) <sub>· Mar 2025</sub>
- [The Future of Data Engineering in the AI Era](https://medium.com/@mohamedmeqlad9/the-future-of-data-engineering-in-the-ai-era-3867370fd2dd) <sub>· Feb 2025</sub>
- [Installing Apache Airflow on Docker (Ubuntu)](https://medium.com/@mohamedmeqlad9/installing-apache-airflow-on-docker-ubuntu-3a06640cf0a9) <sub>· Dec 2023</sub>
<!-- MEDIUM:END -->

All posts are on [Medium](https://medium.com/@mohamedmeqlad9).

### 📡 Say hello

If you're hiring for data engineering, I'd like to hear from you on [LinkedIn](https://www.linkedin.com/in/mohamedmeqlad/) or by [email](mailto:mohamedmeqlad9@gmail.com). I also post on [Medium](https://medium.com/@mohamedmeqlad9) and [X](https://x.com/mohamedmeqlad99). Everything here is also on my [portfolio site](https://my-personal-webiste-mohamedmeqlad99s-projects.vercel.app).

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/footer-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/footer-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/footer.svg#still">
  <img src="assets/footer.svg" width="100%" alt="Thanks for stopping by. A rocket lifts off from a planet's horizon. End of stream, offset committed.">
</picture></p>

<p align="center"><img src="https://komarev.com/ghpvc/?username=mohamedmeqlad99&label=space%20travelers&color=a78bfa&style=for-the-badge" alt="Visitor count"></p>
