# ❄️ Winter Care

**A cloud-powered winter health monitoring and analysis platform.**

Winter Care is a Python-based web application designed to collect health-related information, analyze user responses, and maintain historical health records along with local environmental temperature.

The platform combines Streamlit with AWS serverless services to provide an interactive dashboard and scalable data-storage infrastructure.

---

## 📌 Project Overview

Winter Care focuses on making winter-related health monitoring more accessible through a simple and interactive interface.

Users can:
- Submit health-related information through a questionnaire.
- Include their local temperature as environmental context.
- View health analysis and associated statements.
- Monitor historical health records.
- Explore health-related trends through interactive charts.

The application maintains historical records so that users can observe changes over time instead of relying only on the latest analysis.

---

## 🏗️ System Architecture

The project follows a serverless backend architecture where AWS Lambda handles backend operations and DynamoDB maintains persistent records.

### Architecture Diagram

```mermaid
flowchart TD
    U[User] --> SF[Streamlit Frontend]

    SF --> Q[Questionnaire]
    SF --> D[Dashboard]

    Q --> API[Amazon API Gateway]

    API --> L1[AWS Lambda]
    L1 --> R[Survey Generation / Processing]

    Q --> API2[Amazon API Gateway]
    API2 --> L2[AWS Lambda]

    L2 --> DB[(Amazon DynamoDB)]

    DB --> L2
    L2 --> SF

    DB --> D
```

### Application Data Flow

1. The user interacts with the Streamlit application.
2. The questionnaire collects user responses and local temperature.
3. The frontend communicates with backend endpoints exposed through Amazon API Gateway.
4. AWS Lambda handles the backend processing and database operations.
5. Analysis records are stored in Amazon DynamoDB.
6. The dashboard retrieves historical records and presents them using charts and visualizations.

---

## ☁️ AWS Services Used

### 1. Amazon API Gateway

API Gateway acts as the communication layer between the Streamlit frontend and serverless backend.

**Responsibilities:**
- Exposes HTTP endpoints to the frontend.
- Receives incoming API requests.
- Integrates with AWS Lambda.
- Returns backend responses to the application.

### 2. AWS Lambda

AWS Lambda provides serverless compute functionality without requiring a continuously running backend server.

**Responsibilities:**
- Handles API requests.
- Processes questionnaire-related operations.
- Handles analysis data storage.
- Communicates with DynamoDB.

Lambda allows backend operations to execute on demand.

### 3. Amazon DynamoDB

DynamoDB is used as the persistent NoSQL database for storing historical health analysis records.

**Table:** `Analysis data`

| Attribute | Description |
|---|---|
| `date` | Partition key representing the record date |
| `timestamp` | UTC timestamp of the analysis |
| `healthpoints` | Health analysis points |
| `statements` | Associated analysis statements |
| `temperature` | Local temperature in Celsius |

**Database design:**

- Partition Key: `date`
- Sort Key: `timestamp`
- Historical records can be retrieved by date.
- UTC timestamps allow conversion into the user's local timezone when displaying records.

This structure supports date-based historical data retrieval.

---

## 📊 Dashboard and Data Visualization

The dashboard provides a visual representation of historical health analysis data.

It uses charts to make changes in health-related indicators easier to understand.

**Dashboard capabilities:**
- Historical health analysis.
- Health points visualization.
- Date-based record analysis.
- Temperature information.
- Analysis statements.

The application uses Python data-processing libraries to prepare records for visualization.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive frontend |
| Pandas | Data processing |
| Altair | Data visualization |
| AWS API Gateway | HTTP API management |
| AWS Lambda | Serverless backend |
| Amazon DynamoDB | NoSQL database |
| Docker | Application containerization |

---

## 🐳 Docker Deployment

Winter Care is containerized using Docker to simplify deployment and maintain consistency across environments.

### Build Docker Image

```bash
docker build -t winter-care .
```

### Run Container

```bash
docker run -d \
  --name winter-care \
  -p 8501:8501 \
  winter-care
```

The application will be accessible at:

```text
http://localhost:8501
```

### Docker Hub

Pull the published image:

```bash
docker pull priyanshuyashsh/winter-care:latest
```

Run the image:

```bash
docker run -d \
  --name winter-care \
  -p 8501:8501 \
  priyanshuyashsh/winter-care:latest
```

---

## ⚙️ Local Development Setup

### Prerequisites

- Python 3.11+
- pip
- AWS account
- Configured AWS credentials
- Docker (optional)

### Installation

Clone the repository:

```bash
git clone https://github.com/priyanshusharmash/winter-care.git
cd winter-care
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your AWS credentials using environment variables or an appropriate AWS credential provider.

Example:

```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=ap-south-1
```

Run the Streamlit application:

```bash
streamlit run frontend/app.py
```

---

## 🔐 Security Considerations

- AWS credentials should never be committed to GitHub.
- IAM permissions should follow the principle of least privilege.
- API endpoints should use appropriate authorization and validation.
- Sensitive configuration should be maintained outside the source code.

For EC2 deployments, IAM instance roles are preferred over manually passing AWS access keys.

---

## 🎯 Project Objectives

- Build a practical winter health monitoring platform.
- Explore AWS serverless architecture.
- Implement persistent historical data storage.
- Integrate cloud APIs with a Python frontend.
- Visualize historical data through interactive charts.
- Deploy applications using Docker.

---

## 📚 Learning Outcomes

Through Winter Care, the project explores:

- Serverless application development using AWS Lambda.
- REST API integration using API Gateway.
- NoSQL database design using DynamoDB.
- Python-based data processing and visualization.
- Docker image creation and deployment.
- Cloud-based application architecture.

---

**Winter Care – Combining cloud computing, data visualization, and health monitoring in one application.**