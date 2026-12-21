# Agentic Text-to-SQL PostgreSQL System

[**Open website**](https://rameshwor34.github.io/Fusemachines-Week-3-Gen-AI-agentic-text-to-sql-postgresql/)

An end-to-end Text-to-SQL and agentic query execution system developed progressively across four interconnected tasks. The project evolves from structured natural-language query understanding and SQL generation into a modular execution pipeline with SQL validation, PostgreSQL integration, error handling, retry logic, evaluation, and a FastAPI interface.

The project uses the same PostgreSQL database, schema, and seeded dataset throughout the four-task progression.

---

## Overview

This project demonstrates the progressive development of a natural-language database querying system.

Instead of implementing four independent assignments, each task builds upon the previous stage and adds another layer of functionality:

```text
Task 1
   │
   ▼
Natural Language Query Understanding
   │
   ▼
Task 2
   │
   ▼
Structured Query Decomposition → SQL Generation
   │
   ▼
Task 3
   │
   ▼
SQL Validation → PostgreSQL Execution → Error Handling
   │
   ▼
Task 4
   │
   ▼
Agentic Orchestration → Retry Logic → Evaluation → FastAPI
```

The final system provides a modular architecture for accepting natural-language questions, generating SQL, validating the generated query, executing it against PostgreSQL, handling failures, and returning structured results.

---

## Project Goals

The primary goals of the project are to:

* Convert natural-language questions into structured database queries.
* Generate SQL from structured query representations.
* Validate SQL before database execution.
* Execute read-only queries against PostgreSQL.
* Handle database execution failures.
* Introduce retry-based agentic execution.
* Evaluate the query execution pipeline on a predefined question set.
* Expose the final agent through a REST API.
* Demonstrate the progressive relationship between query understanding, SQL generation, execution, and agent orchestration.

---

# Task 1 — Query Understanding

The first stage establishes the foundation for natural-language database querying.

A natural-language question is analyzed and represented using structured components such as:

* Intent
* Tables
* Columns
* Filters
* Joins

For example:

```text
Show all orders placed by customers in Germany
```

can be represented as:

```python
{
    "intent": "Retrieve orders",
    "tables": ["orders", "customers"],
    "columns": ["orderNumber", "customerName"],
    "filters": ["country = 'Germany'"],
    "joins": [
        {
            "table": "customers c",
            "on": "orders.customerNumber = c.customerNumber"
        }
    ]
}
```

This structured representation separates natural-language understanding from the SQL generation process.

---

# Task 2 — Structured SQL Generation

Task 2 builds directly upon the structured representation created in the previous stage.

The system converts the decomposition into an SQL statement by constructing:

* `SELECT`
* `FROM`
* `JOIN`
* `WHERE`

clauses.

For example:

```text
Structured Query
      ↓
SQL Generator
      ↓
SQL Statement
```

A structured query involving orders and customers can produce SQL similar to:

```sql
SELECT orderNumber, customerName
FROM orders
JOIN customers c
    ON orders.customerNumber = c.customerNumber
WHERE country = 'Germany';
```

This stage establishes a modular boundary between query decomposition and SQL generation.

---

# Task 3 — SQL Validation and Execution

Task 3 introduces the database execution layer.

Generated SQL is first passed through a validation stage before being sent to PostgreSQL.

The validator establishes a basic read-only safety boundary by allowing `SELECT` statements while blocking potentially destructive operations such as:

```text
DELETE
DROP
UPDATE
INSERT
ALTER
```

The Task 3 pipeline is:

```text
Natural Language Question
          ↓
Structured Decomposition
          ↓
SQL Generation
          ↓
SQL Validation
          ↓
PostgreSQL Execution
          ↓
Result / Error
```

The execution layer also handles database errors and provides an initial mechanism for attempting a corrected query when execution fails.

---

# Task 4 — Agentic Query Execution

Task 4 builds an agent orchestration layer on top of the previous components.

The agent coordinates the complete workflow:

```text
                  User Question
                       │
                       ▼
              Query Decomposition
                       │
                       ▼
                 SQL Generation
                       │
                       ▼
                 SQL Validation
                       │
                 ┌─────┴─────┐
                 │           │
              Invalid       Valid
                 │           │
                 ▼           ▼
              Failure     Execution
                             │
                       ┌─────┴─────┐
                       │           │
                    Success       Error
                       │           │
                       ▼           ▼
                    Result       Retry
                                   │
                                   ▼
                            Up to 3 Attempts
```

The agent maintains execution information including:

* Original question
* Query decomposition
* Generated SQL
* Execution time
* Execution errors
* Final execution status

Successful executions are summarized, while failed executions are reported after the configured retry limit.

---

# Architecture

```text
agentic-text-to-sql-postgresql/
│
├── task4_agent/
│   ├── agent.py
│   ├── database.py
│   ├── evaluation.py
│   ├── executor.py
│   ├── main.py
│   ├── sql_generator.py
│   └── validator.py
│
├── w3t3/
│   ├── database.py
│   ├── executor.py
│   ├── main.py
│   ├── pipeline.py
│   ├── sql_generator.py
│   └── validator.py
│
├── seed.sql
├── sql_questions_only.csv
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Core Components

## `task4_agent/agent.py`

Implements the main agent orchestration logic.

The agent coordinates SQL generation, validation, execution, logging, result summarization, and retry behavior.

---

## `task4_agent/database.py`

Provides the PostgreSQL connection layer using `psycopg`.

Database credentials are loaded from environment variables rather than being stored directly in source code.

---

## `task4_agent/sql_generator.py`

Generates SQL statements from the natural-language question and structured decomposition.

The current implementation uses rule-based query generation.

---

## `task4_agent/validator.py`

Validates generated SQL before execution.

The validator ensures that the query is a `SELECT` statement and blocks dangerous database operations.

---

## `task4_agent/executor.py`

Connects to PostgreSQL and executes validated SQL statements.

It returns:

* Query results
* Execution status
* Error information when execution fails

---

## `task4_agent/evaluation.py`

Runs a predefined collection of natural-language questions and calculates the proportion of successfully executed queries.

The evaluation dataset includes questions covering products, customers, orders, employees, offices, payments, and other database entities.

---

## `task4_agent/main.py`

Provides the FastAPI interface for the Task 4 agent.

The main API endpoint is:

```text
POST /agent/sql
```

---

## `w3t3/pipeline.py`

Implements the Task 3 processing pipeline by connecting SQL generation, validation, execution, and error handling.

---

# Database

The project uses PostgreSQL as its relational database backend.

The repository includes:

```text
seed.sql
```

which contains the database schema and seeded dataset used throughout the assignment.

The database configuration is provided through environment variables.

Create a local `.env` file:

```env
DB_NAME=fuse_assignment
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

The `.env` file must never be committed to GitHub.

---

# Example Queries

The Task 4 evaluation pipeline contains natural-language questions such as:

```text
List all products
Get all customers
Show all orders
List all employees
Get all offices
Show product names and prices
Get orders with customer names
Count customers per country
Total payments per customer
Average product price
Max payment amount
```

These questions demonstrate different database-querying intents and provide a simple evaluation set for the final agent.

---

# FastAPI Interface

The final Task 4 implementation exposes the agent through FastAPI.

### Endpoint

```text
POST /agent/sql
```

### Example Request

```json
{
    "question": "List all products"
}
```

The endpoint processes the question through the agent pipeline and returns information including:

* Generated SQL
* Query result
* Result summary
* Execution status
* Agent logs

The API can be started using:

```bash
uvicorn task4_agent.main:app --reload
```

---

# Evaluation

The Task 4 evaluation module executes a predefined dataset of natural-language questions.

For every question, the system records:

* Question
* Generated SQL
* Execution status
* Result summary

The evaluation calculates:

```text
Accuracy = Successful Queries / Total Queries
```

This provides a basic measurement of how reliably the pipeline executes the evaluation queries.

---

# SQL Safety

Because the system executes generated SQL against a PostgreSQL database, validation is performed before execution.

The current validator blocks:

```text
DELETE
DROP
UPDATE
INSERT
ALTER
```

and requires generated statements to begin with:

```sql
SELECT
```

This creates a basic read-only execution boundary for the database agent.

---

# Technology Stack

| Technology    | Purpose                        |
| ------------- | ------------------------------ |
| Python        | Core implementation            |
| PostgreSQL    | Relational database            |
| Psycopg       | PostgreSQL connectivity        |
| FastAPI       | REST API                       |
| Uvicorn       | ASGI server                    |
| python-dotenv | Environment configuration      |
| SQL           | Query generation and execution |

---

# Installation

## 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/agentic-text-to-sql-postgresql.git
cd agentic-text-to-sql-postgresql
```

## 2. Create a Virtual Environment

```bash
python -m venv .venv
```

## 3. Activate the Environment on Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Configure PostgreSQL

Create a `.env` file using the following structure:

```env
DB_NAME=fuse_assignment
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

## 6. Initialize the Database

Use the provided `seed.sql` file to create and populate the required PostgreSQL database.

---

# Running the Project

### Task 3

Navigate into the Task 3 directory:

```powershell
cd w3t3
```

Run:

```powershell
python main.py
```

### Task 4

From the repository root:

```powershell
python task4_agent/evaluation.py
```

To start the FastAPI application:

```powershell
uvicorn task4_agent.main:app --reload
```

---

# Project Progression Summary

The central idea of this project is the progression from simple query understanding to an agentic database execution system.

| Task   | Main Contribution                                                  |
| ------ | ------------------------------------------------------------------ |
| Task 1 | Natural-language query understanding and structured decomposition  |
| Task 2 | Conversion of structured representations into SQL                  |
| Task 3 | SQL validation, PostgreSQL execution, and error handling           |
| Task 4 | Agent orchestration, retry logic, evaluation, logging, and FastAPI |

Each stage provides functionality that is reused by the next stage, creating a progressively more complete database-querying architecture.

---

# Current Implementation

The current SQL generation layer is primarily rule-based. It maps natural-language patterns and structured decompositions to SQL statements.

This provides a clear baseline architecture for future integration with modern generative AI systems.

The architecture can subsequently be extended with an LLM-based SQL generation layer while retaining the existing validation, execution, evaluation, and API components.

---

# Future Improvements

Potential extensions include:

* LLM-based SQL generation
* Schema-aware prompting
* Automatic schema discovery
* More robust natural-language query decomposition
* Complex multi-table join generation
* Semantic query planning
* Structured tool calling
* SQL parsing and AST-based validation
* Improved automatic SQL correction using PostgreSQL errors
* Stronger read-only database permissions
* Comprehensive unit and integration testing
* Execution accuracy and semantic correctness evaluation
* Dockerized PostgreSQL deployment
* Structured agent tracing and observability
* Support for conversational database queries

---

# Learning Outcomes

This project demonstrates the progressive construction of a database question-answering and query execution system.

Through the four-task sequence, the project covers:

* Natural-language database interfaces
* Query decomposition
* Structured representations
* SQL generation
* SQL validation
* PostgreSQL integration
* Database tool execution
* Error handling
* Retry mechanisms
* Evaluation
* Agent orchestration
* REST API development

The final architecture demonstrates how individually developed components can be composed into a larger agentic database system.
