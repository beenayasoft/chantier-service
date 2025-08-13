# API Documentation: Budget (Lines and Expenses)

This document provides a detailed description of the API endpoints for managing the budget module, which includes budget lines and their associated expenses.

## Endpoints for Budget Lines (`/api/budget-lines/`)

Handled by `budget.views.BudgetLineViewSet`.

### 1. List Budget Lines

- **Method**: `GET`
- **URL**: `/api/budget-lines/`
- **Description**: Retrieves a paginated list of budget lines for a site.
- **Response Payload (`200 OK`)**: A list of budget line objects, serialized with `BudgetLineListSerializer`.
  ```json
  {
      "count": 1,
      "next": null,
      "previous": null,
      "results": [
          {
              "id": 1,
              "description": "Fondations et maçonnerie",
              "category": "Gros Œuvre",
              "total_cost_planned": "50000.00",
              "actual_cost_total": "52500.00",
              "cost_variance": "2500.00",
              "cost_variance_percentage": 5.0,
              "progress_percentage": "100.00"
          }
      ]
  }
  ```
- **Query Parameters**:
  - `site_id`: **(Required)** Filter by site ID. E.g., `?site_id=1`.
  - `category`: Filter by category name. E.g., `?category=Gros%20Œuvre`.
  - `search`: Text search on `category` and `description` fields.
  - `ordering`: Sort the results. E.g., `?ordering=category`. Choices: `category`, `total_cost_planned`, `description`.

### 2. Create a Budget Line

- **Method**: `POST`
- **URL**: `/api/budget-lines/`
- **Description**: Creates a new budget line for a site.
- **Request Payload**: A JSON object with budget line details, based on `BudgetLineSerializer`.
  ```json
  {
      "site": 1,
      "description": "Installation électrique",
      "category": "Second Œuvre",
      "estimated_quantity": "100.00",
      "unit": "m2",
      "unit_cost_planned": "150.00",
      "total_cost_planned": "15000.00",
      "unit_selling_price": "180.00",
      "total_selling_price": "18000.00",
      "progress_percentage": "0.00"
  }
  ```
- **Response Payload (`201 Created`)**: The full budget line object.

### 3. Retrieve, Update, Delete a Budget Line

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/budget-lines/{id}/`
- **Description**: Standard CRUD operations for a specific budget line.
- **Response (`GET`)**: The full budget line object, serialized with `BudgetLineSerializer`, including calculated fields like `actual_cost_total` and `cost_variance`.

### 4. Get Budget Summary (Custom Action)

- **Method**: `GET`
- **URL**: `/api/budget-lines/summary/`
- **Description**: Provides a financial summary for a site, grouping costs by category.
- **Query Parameters**:
  - `site_id`: **(Required)** The ID of the site to summarize.
- **Response (`200 OK`)**:
  ```json
  {
      "total_planned": 120000.00,
      "total_actual": 115000.00,
      "total_variance": -5000.00,
      "categories": {
          "Gros Œuvre": {
              "planned": 50000.00,
              "actual": 52500.00,
              "variance": 2500.00
          },
          "Second Œuvre": {
              "planned": 70000.00,
              "actual": 62500.00,
              "variance": -7500.00
          }
      }
  }
  ```

---

## Endpoints for Expenses (`/api/expenses/`)

Handled by `budget.views.ExpenseViewSet`.

### 1. List Expenses

- **Method**: `GET`
- **URL**: `/api/expenses/`
- **Description**: Retrieves a list of expenses, filterable by site or budget line.
- **Response Payload (`200 OK`)**: A list of expense objects, serialized with `ExpenseListSerializer`.
- **Query Parameters**:
  - `site_id`: Filter by site ID.
  - `budget_line_id`: Filter by budget line ID.
  - `expense_type`: Filter by type. Choices: `labor`, `supply`, `subcontract`, `equipment`, `other`.
  - `is_manual`: Filter by manual entry status (`true` or `false`).
  - `search`: Text search on `description`, `source_system`, and `source_reference`.

### 2. Create an Expense

- **Method**: `POST`
- **URL**: `/api/expenses/`
- **Description**: Creates a new expense and links it to a budget line.
- **Request Payload**: A JSON object with expense details, based on `ExpenseSerializer`.
  ```json
  {
      "budget_line": 1,
      "expense_type": "supply",
      "amount": "1250.50",
      "description": "Achat ciment et sable",
      "expense_date": "2024-07-20",
      "source_system": "erp",
      "source_reference": "PO-98765",
      "is_manual": true
  }
  ```
- **Response Payload (`201 Created`)**: The full expense object.

### 3. Retrieve, Update, Delete an Expense

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/expenses/{id}/`
- **Description**: Standard CRUD operations for a specific expense.

### 4. Toggle Manual Status (Custom Action)

- **Method**: `PATCH`
- **URL**: `/api/expenses/{id}/toggle_manual/`
- **Description**: Toggles the `is_manual` boolean field for an expense.
- **Response (`200 OK`)**: The updated expense object.
