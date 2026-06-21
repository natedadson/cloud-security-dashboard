# Cloud Security Dashboard

**Unified Streamlit Dashboard for AWS Cloud Security Tools**

*Research Project by Nathaniel Dadson | Independent Security Research*

---

## Overview

### The Problem

Cloud security teams often rely on multiple tools to assess IAM risks, service account exposure, and privilege escalation paths. These tools typically operate independently, requiring analysts to switch between interfaces and manually correlate findings.

### The Solution

**Cloud Security Dashboard** provides a unified Streamlit-based interface that combines multiple cloud security analysis tools into a single platform, enabling faster and more effective security assessments.

Currently integrated tools:

1. Service Account Governor – AWS machine identity risk scoring
2. Cloud Attack Path Finder – IAM privilege escalation and attack path discovery

---

## Key Features

### Dashboard Overview

* Unified security posture dashboard
* One-click analysis execution
* Quick metrics and summaries
* Repository links and project documentation
* Consolidated reporting

### Service Account Governor Module

* Execute service account risk analysis
* Upload and visualize CSV findings
* Interactive risk distribution charts
* Detailed findings table
* Risk score summaries

### Cloud Attack Path Finder Module

* Build IAM privilege graphs
* Discover privilege escalation paths
* Visualize IAM relationships
* Network graph rendering
* Attack path exploration

### Combined Security Report

* Unified security metrics
* Overall risk summary
* Consolidated findings
* Export-ready reporting

---

## Architecture

```mermaid
flowchart TD

    subgraph Dashboard["Cloud Security Dashboard"]

        UI["Streamlit Web Interface"]

        subgraph Modules["Security Modules"]

            SAG["Service Account Governor
            Risk Scoring
            CSV Analysis
            Visual Analytics"]

            APF["Cloud Attack Path Finder
            Graph Building
            Attack Path Discovery
            Visualization"]

        end

        subgraph Data["Data Sources"]

            CSV["CSV Reports"]
            GRAPH["Privilege Graphs"]
            LIVE["Live AWS Environment"]

        end

        UI --> SAG
        UI --> APF

        SAG --> CSV
        SAG --> LIVE

        APF --> GRAPH
        APF --> LIVE

    end
```

---

## Prerequisites

| Requirement              | Version             |
| ------------------------ | ------------------- |
| Python                   | 3.9+                |
| AWS CLI                  | 2.x+                |
| AWS Account              | Free Tier Supported |
| Service Account Governor | Latest              |
| Cloud Attack Path Finder | Latest              |

---

## Installation

### 1. Clone All Repositories

```bash
mkdir ~/cloud-security-projects

cd ~/cloud-security-projects

git clone https://github.com/natedadson/service-account-governor.git
git clone https://github.com/natedadson/cloud-attack-path-finder.git
git clone https://github.com/natedadson/cloud-security-dashboard.git
```

### 2. Create Virtual Environment

```bash
cd cloud-security-dashboard

python3 -m venv venv

source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

pip install -r ../service-account-governor/requirements.txt

pip install -r ../cloud-attack-path-finder/requirements.txt
```

### 4. Configure AWS Credentials

```bash
aws configure --profile service-account-governor

aws configure --profile cloud-attack-path-finder
```

### 5. Link Project Dependencies

```bash
ln -s ../service-account-governor ./service-account-governor

ln -s ../cloud-attack-path-finder ./cloud-attack-path-finder
```

Alternative:

```bash
cp -r ../service-account-governor .

cp -r ../cloud-attack-path-finder .
```

---

## Running the Dashboard

```bash
cd ~/cloud-security-projects/cloud-security-dashboard

source venv/bin/activate

streamlit run dashboard.py
```

### Access URLs

```text
Local:   http://localhost:8501

Network: http://<your-ip-address>:8501
```

---

## Navigation

The dashboard contains four primary sections:

### 🏠 Overview

* Dashboard homepage
* Security metrics
* Project information
* Quick actions

### 👤 Service Account Governor

* Service account analysis
* Risk scoring
* CSV visualization
* Findings review

### 🔗 Attack Path Finder

* IAM graph generation
* Privilege escalation detection
* Attack path visualization
* Relationship analysis

### 📊 Combined Report

* Unified findings
* Security posture summary
* Export-ready report

---

## Module Capabilities

### Service Account Governor

| Feature          | Description                             |
| ---------------- | --------------------------------------- |
| Run Analysis     | Execute service account risk assessment |
| CSV Upload       | Import previous findings                |
| Visual Analytics | Charts and dashboards                   |
| Risk Tables      | Detailed findings view                  |
| Scoring Engine   | Machine identity risk scoring           |

### Cloud Attack Path Finder

| Feature        | Description                      |
| -------------- | -------------------------------- |
| Graph Building | Generate IAM privilege graphs    |
| Path Detection | Find escalation paths            |
| Visualization  | Interactive relationship mapping |
| Path Explorer  | Detailed attack path review      |

### Combined Reporting

| Feature         | Description                   |
| --------------- | ----------------------------- |
| Unified Metrics | Combined dashboard statistics |
| Risk Summary    | Overall posture assessment    |
| Reporting       | Consolidated findings         |
| Export Support  | Future PDF generation         |

---

## Project Structure

```text
cloud-security-dashboard/
│
├── README.md
├── requirements.txt
├── .gitignore
├── dashboard.py
│
├── service-account-governor/
│
├── cloud-attack-path-finder/
│
└── outputs/
```

---

## Technology Stack

| Technology | Purpose                    |
| ---------- | -------------------------- |
| Streamlit  | Dashboard Framework        |
| Plotly     | Interactive Visualizations |
| NetworkX   | Graph Analysis             |
| Matplotlib | Graph Rendering            |
| Pandas     | Data Processing            |
| Boto3      | AWS Integration            |

---

## Screenshots

### Overview Dashboard

Displays key metrics and project navigation.

### Service Account Governor

Visual risk distribution and detailed findings.

### Cloud Attack Path Finder

IAM relationship graphs and privilege escalation paths.

### Combined Report

Unified security posture reporting.

---

## Development Roadmap

| Feature                              | Status     |
| ------------------------------------ | ---------- |
| Dashboard Framework                  | ✅ Complete |
| Service Account Governor Integration | ✅ Complete |
| Attack Path Finder Integration       | ✅ Complete |
| Live AWS Analysis                    | ✅ Complete |
| CSV Upload Support                   | ✅ Complete |
| Interactive Visualizations           | ✅ Complete |
| Combined Reporting                   | ✅ Complete |
| PDF Report Generation                | 📅 Planned |
| Dark Mode Theme                      | 📅 Planned |
| PDF/PNG Export                       | 📅 Planned |

---

## Troubleshooting

### Module Not Found

```bash
pip install -r requirements.txt
```

### Service Account Governor Not Found

```bash
ln -s ../service-account-governor ./service-account-governor
```

### Cloud Attack Path Finder Not Found

```bash
ln -s ../cloud-attack-path-finder ./cloud-attack-path-finder
```

### AWS Profile Missing

```bash
aws configure --profile service-account-governor

aws configure --profile cloud-attack-path-finder
```

---

## Related Projects

### Service Account Governor

AWS machine identity risk scoring and governance.

Repository:

https://github.com/natedadson/service-account-governor

### Cloud Attack Path Finder

IAM privilege escalation detection and attack path discovery.

Repository:

https://github.com/natedadson/cloud-attack-path-finder

---

## Research Goals

This project supports ongoing research in:

* Cloud Identity Entitlement Management (CIEM)
* Machine Identity Security
* Cloud Detection and Response (CDR)
* IAM Risk Analysis
* Attack Path Management
* AI-Assisted Cloud Security

---

## License

MIT License

See the LICENSE file for details.

---

## Author

**Nathaniel Dadson**

Independent Security Researcher

Areas of Focus:

* Cloud Security
* Identity Security
* AI for Cybersecurity
* Cloud Detection & Response
* CIEM Research

GitHub:

https://github.com/natedadson

---

## Disclaimer

This project is an independent research initiative and is provided for educational and security research purposes only.

The views expressed in this repository do not represent those of any employer or affiliated organization.

---

**Last Updated:** June 2026
