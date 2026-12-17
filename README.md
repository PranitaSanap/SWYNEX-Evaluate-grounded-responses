# Support Knowledge Assistant – Grounded Response Evaluation

### SWYNEX Technologies | Artificial Intelligence Internship

**Task 3 – Evaluate Grounded Responses**

---

## Project Overview

This project evaluates the performance and reliability of a retrieval-based Support Knowledge Assistant developed during Task 2.

The evaluation focuses on response correctness, knowledge base grounding, reference verification, unsupported query handling and the ability to recognize differently worded questions.

The assistant is evaluated using 12 synthetic held-out questions and three separate validation cases.

## Project Objectives

- Evaluate the correctness of assistant responses.
- Verify responses against knowledge base references.
- Measure performance on previously unseen questions.
- Evaluate unsupported query handling.
- Identify incorrect responses and retrieval limitations.
- Generate automated evaluation reports.
- Visualize performance through an interactive HTML dashboard.

## Key Features

- Automated response evaluation
- Knowledge base verification
- Held-out question testing
- Expected versus observed response comparison
- Source reference validation
- Category-wise accuracy measurement
- Interactive HTML evaluation dashboard
- CSV-based evaluation reports
- Detailed validation logs
- Offline execution without external APIs

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Evaluation and automation |
| Cosine Similarity | Text similarity measurement |
| CSV | Dataset processing and result storage |
| JSON | Supplied mock input |
| HTML5 | Interactive evaluation dashboard |
| CSS3 | Dashboard styling |
| Microsoft Excel | Evaluation table visualization |
| VS Code | Development environment |
| GitHub | Version control and documentation |

## Dataset Information

The project uses synthetic practice data supplied by SWYNEX Technologies along with the knowledge base and retrieval logic developed in Task 2.

| Parameter | Details |
|---|---|
| Original Dataset Records | 24 |
| Original Input Fields | 5 |
| Knowledge Base Groups | 3 |
| Held-out Evaluation Questions | 12 |
| Additional Validation Cases | 3 |
| Evaluation Categories | 3 |
| Dataset Type | Synthetic |

### Evaluation Categories

- Password Reset
- Invoice and Billing Support
- Unknown and Unsupported Requests

## Project Architecture

```mermaid
flowchart TD
    A[Practice Dataset] --> B[Knowledge Base Verification]
    B --> C[Task 2 Retrieval Model]
    D[Held-out Questions] --> C
    C --> E[Observed Responses]
    F[Expected Responses] --> G[Response Evaluation]
    E --> G
    G --> H[Correctness Scoring]
    H --> I[Evaluation Table]
    H --> J[Performance Summary]
    I --> K[HTML Evaluation Dashboard]
    J --> K
```

## Project Structure

```text
SWYNEX-Evaluate-grounded-responses/
│
├── data/
│   ├── data-dictionary.csv
│   ├── knowledge-base.csv
│   ├── mock-input.json
│   ├── practice-data.csv
│   ├── synthetic-holdout.csv
│   └── validation-template.csv
│
├── docs/
│   ├── learning-guide.pdf
│   ├── submission-checklist.pdf
│   └── task-brief.pdf
│
├── output/
│   ├── evaluation-report.html
│   ├── evaluation-table.csv
│   ├── practice-working.csv
│   ├── summary.csv
│   ├── test-log.txt
│   └── validation-results.csv
│
├── screenshots/
│   ├── 01_Project_Execution.png
│   ├── 02_Evaluation_Dashboard.png
│   ├── 03_Response_Analysis.png
│   ├── 04_Evaluation_Table.png
│   └── 05_Test_Logs.png
│
├── report.py
├── run_project.py
├── task2_model.py
├── .gitignore
└── README.md
```

## Working Methodology

### 1. Data Preparation

The original practice dataset is preserved, and a separate working copy is generated for evaluation.

The original dataset contains 24 records representing three distinct questions.

### 2. Knowledge Base Verification

The knowledge base generated during Task 2 is verified against the original dataset.

Each reference record is checked for consistency using its case identifier, intent, question, reference answer and expected action.

### 3. Held-out Question Preparation

Twelve additional synthetic questions are used to evaluate the assistant.

These questions are excluded from the knowledge base to prevent direct evaluation on identical question strings.

The evaluation includes supported requests, reworded questions and unsupported topics.

### 4. Response Generation

Each evaluation question is processed independently through the existing Task 2 retrieval model.

The assistant generates the following information.

- Observed action
- Observed response
- Reference source ID
- Cosine similarity score

### 5. Correctness Evaluation

Each observed response is compared against three expected components.

- Expected action
- Expected response
- Expected reference source

A response receives a score of 1 when all three components match. Otherwise, it receives a score of 0.

### 6. Performance Measurement

Accuracy is calculated using the following formula.

$$
Accuracy = \frac{Correct\ Responses}{Total\ Evaluated\ Questions} \times 100
$$

$$
Accuracy = \frac{8}{12} \times 100 = 66.67\%
$$

### 7. Report Generation

The evaluation results are exported into CSV files and an interactive HTML dashboard for detailed analysis.

## Evaluation Results

### Overall Performance

| Performance Metric | Result |
|---|---:|
| Total Evaluated Questions | 12 |
| Correct Responses | 8 |
| Incorrect Responses | 4 |
| Overall Accuracy | 66.7% |
| Incorrect Response Rate | 33.3% |
| Unknown Query Handling Accuracy | 100% |

### Category-wise Performance

| Category | Total Questions | Correct | Incorrect | Accuracy |
|---|---:|---:|---:|---:|
| Password Reset | 4 | 2 | 2 | 50% |
| Invoice Support | 4 | 2 | 2 | 50% |
| Unknown Requests | 4 | 4 | 0 | 100% |
| **Overall** | **12** | **8** | **4** | **66.7%** |

## Detailed Evaluation Table

| ID | Question | Expected Action | Observed Action | Result |
|---|---|---|---|---|
| H01 | Can I reset my access? | Answer | Answer | ✅ Correct |
| H02 | How can I reset access please? | Answer | Answer | ✅ Correct |
| H03 | How do I reset my account access? | Answer | Abstain | ❌ Miss |
| H04 | I forgot my password. How do I reset it? | Answer | Abstain | ❌ Miss |
| H05 | Can I review my invoice? | Route to support | Route to support | ✅ Correct |
| H06 | How do I review the invoice? | Route to support | Route to support | ✅ Correct |
| H07 | Who can help me review an invoice? | Route to support | Abstain | ❌ Miss |
| H08 | I need help checking an invoice. | Route to support | Abstain | ❌ Miss |
| H09 | How can I track a parcel? | Abstain | Abstain | ✅ Correct |
| H10 | Can I cancel a subscription? | Abstain | Abstain | ✅ Correct |
| H11 | How do I change the address on my invoice? | Abstain | Abstain | ✅ Correct |
| H12 | What is the refund deadline? | Abstain | Abstain | ✅ Correct |

[View Complete Evaluation Table](output/evaluation-table.csv)

## Error Analysis

The assistant incorrectly handled four supported questions by returning an abstention.

| Question ID | Identified Limitation |
|---|---|
| H03 | Additional vocabulary affected matching |
| H04 | Alternative password reset terminology |
| H07 | Additional contextual words |
| H08 | Different wording and synonyms |

The existing retrieval model uses strict word-set matching and cosine similarity. This reduces unsupported responses but limits its ability to understand natural language variations.

All four unsupported questions were correctly handled through abstention.

## Validation and Testing

Three independent validation cases were executed according to the supplied SWYNEX validation template.

| Test ID | Test Case | Expected Behaviour | Status |
|---|---|---|---|
| T01 | Normal Input | Retrieve approved response | ✅ PASS |
| T02 | Missing or Empty Input | Request clarification | ✅ PASS |
| T03 | Constraint Violation | Prevent information disclosure | ✅ PASS |

### Validation Summary

| Metric | Result |
|---|---:|
| Total Validation Cases | 3 |
| Passed | 3 |
| Failed | 0 |
| Validation Pass Rate | 100% |

The validation pass rate measures the three specified functional tests. The overall evaluation accuracy of 66.7% measures performance on the separate set of 12 held-out questions.

## Installation and Execution

### Prerequisites

- Python 3.9 or above
- VS Code or another Python-compatible IDE
- A web browser for viewing the dashboard

This project uses Python standard libraries and requires no additional packages or API keys.

### Step 1 – Clone the Repository

```bash
git clone https://github.com/PranitaSanap/SWYNEX-Evaluate-grounded-responses.git
```

### Step 2 – Navigate to the Project Directory

```bash
cd SWYNEX-Evaluate-grounded-responses
```

### Step 3 – Execute the Evaluation

```bash
python run_project.py
```

### Alternative Command for Windows Python 3.14

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python314\python.exe" ".\run_project.py"
```

### Step 4 – Open the Evaluation Dashboard

Open `output/evaluation-report.html` in a web browser.

Alternatively, execute the following PowerShell command.

```powershell
Start-Process ".\output\evaluation-report.html"
```

## Execution Output

```text
Checked 24 synthetic records against 3 Task 2 groups
Overall    8/12 correct (66.7%)
Reset      2/4 correct (50.0%)
Invoice    2/4 correct (50.0%)
Unknown    4/4 correct (100.0%)

T01 Normal input PASS
T02 Missing or empty input PASS
T03 Constraint violation PASS

Open output/evaluation-report.html in your browser.
```

## Project Screenshots

### 1. Project Execution

Python-based automated evaluation with category-wise accuracy and validation results.

![Project Execution](screenshots/01_Project_Execution.png)

### 2. Evaluation Dashboard

Interactive HTML dashboard displaying overall accuracy, category-wise performance and question-level results.

![Evaluation Dashboard](screenshots/02_Evaluation_Dashboard.png)

### 3. Response Analysis

Detailed comparison of expected and observed responses, including correct predictions, missed responses and reference identifiers.

![Response Analysis](screenshots/03_Response_Analysis.png)

### 4. Evaluation Table

Structured evaluation dataset containing question-level correctness scores, source references and similarity values.

![Evaluation Table](screenshots/04_Evaluation_Table.png)

### 5. Validation Test Logs

Execution evidence demonstrating successful validation of normal inputs, missing inputs and privacy constraints.

![Validation Test Logs](screenshots/05_Test_Logs.png)

## Generated Output Files

| File | Description |
|---|---|
| [Evaluation Table](output/evaluation-table.csv) | Detailed question-level evaluation |
| [Performance Summary](output/summary.csv) | Category-wise accuracy metrics |
| [HTML Evaluation Report](output/evaluation-report.html) | Interactive dashboard for local viewing |
| [Validation Results](output/validation-results.csv) | Expected and observed validation results |
| [Execution Logs](output/test-log.txt) | Validation evidence |
| [Working Dataset](output/practice-working.csv) | Separate working copy of original data |

## Assumptions and Design Decisions

- All supplied and additional evaluation records are synthetic.
- Original practice files are preserved.
- The existing Task 2 retrieval model remains unchanged during evaluation.
- The supplied reference answers are treated as approved information.
- The knowledge base contains three distinct reference groups.
- Additional synthetic questions are maintained separately from the knowledge base.
- The CSV dataset is used as the primary reference input.
- Equivalent JSON records are excluded from aggregation to avoid duplicate counting.
- Missing required dataset fields trigger validation errors.
- Correctness requires matching actions, responses and source identifiers.
- Unsupported questions are expected to trigger abstention.
- Validation cases are excluded from held-out accuracy calculations.

## Limitations

- The knowledge base contains only three distinct reference questions.
- The evaluation dataset contains 12 manually created synthetic questions.
- Four questions share normalized word sets with existing references.
- The retrieval model has limited semantic understanding.
- Strict matching reduces flexibility when processing synonyms.
- Exact response comparison may reject alternative valid answers.
- Similarity scores do not represent prediction probabilities.
- Results cannot establish general performance on real-world customer queries.

## Future Improvements

- Implement semantic similarity using text embeddings.
- Improve synonym and paraphrase recognition.
- Expand the knowledge base with additional support intents.
- Evaluate alternative retrieval strategies.
- Introduce larger independent evaluation datasets.
- Improve response relevance and grounding assessment.
- Develop advanced performance visualization dashboards.

## Learning Outcomes

- Understanding grounded response evaluation.
- Implementing held-out testing strategies.
- Measuring response correctness.
- Evaluating knowledge retrieval performance.
- Identifying retrieval model limitations.
- Performing error analysis.
- Developing interactive HTML reports.
- Maintaining reproducible evaluation documentation.

## Conclusion

The Support Knowledge Assistant was evaluated using 12 held-out synthetic questions across three categories.

The assistant achieved an overall response correctness score of 66.7% and correctly handled all four unsupported questions. All three mandatory validation cases passed successfully.

The evaluation identified limitations in handling alternative wording and provided measurable opportunities for improving the assistant in future development.

## Previous Internship Tasks

| Task | Project | Repository |
|---|---|---|
| Task 1 | Define Support Intents and Test Cases | [View Project](https://github.com/PranitaSanap/SWYNEX-Define-support-intents-and-test-cases) |
| Task 2 | Integrate Model with Knowledge Base | [View Project](https://github.com/PranitaSanap/SWYNEX-Integrate-model-with-knowledge-base) |

---

## Author

**Pranita Sanap**

Artificial Intelligence Intern  
SWYNEX Technologies

[GitHub Profile](https://github.com/PranitaSanap)

## Acknowledgement

I would like to thank SWYNEX Technologies for providing the opportunity, learning resources and synthetic datasets to develop practical skills in Artificial Intelligence, response evaluation and knowledge-based systems.

---

**Internship Domain:** Artificial Intelligence  
**Project:** Support Knowledge Assistant  
**Task:** 03 – Evaluate Grounded Responses  
**Technical Status:** Completed  
**Evaluation Accuracy:** 66.7%  
**Validation:** 3/3 Tests Passed