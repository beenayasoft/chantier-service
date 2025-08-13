# Feature Exploration: Dashboards & Reporting

This document outlines potential new features related to dashboards, reporting, and data exports to enhance user insights and simplify administrative tasks.

---

## 1. Global Project Dashboard

- **User Story**: As a company manager, I want a global dashboard to get a high-level overview of all my construction sites at once, so I can quickly assess overall business health and identify projects that need attention.

- **Value**: Provides a single source of truth for executive oversight. Helps in comparing project performance and making strategic decisions.

### Proposed Endpoint: `GET /api/dashboard/global-summary/`

- **Description**: This endpoint would aggregate key performance indicators (KPIs) from all active sites for the tenant.

- **Response Payload (`200 OK`)**:
  ```json
  {
      "active_sites_count": 15,
      "total_personnel_allocated": 85,
      "overall_progress_percentage": "65.50",
      "budget_summary": {
          "total_planned_cost": "12500000.00",
          "total_actual_cost": "11950000.00",
          "total_variance": "-550000.00"
      },
      "sites_with_budget_overrun": [
          {
              "id": 3,
              "name": "Chantier du Centre",
              "variance": "15000.00"
          }
      ],
      "sites_with_delays": [
          {
              "id": 7,
              "name": "Rénovation Ouest",
              "delayed_tasks_count": 5
          }
      ]
  }
  ```

---

## 2. Comprehensive Site Report Export

- **User Story**: As a site manager, I want to generate and export a complete weekly or monthly report for my site in PDF or CSV format, so I can easily share progress with clients and stakeholders.

- **Value**: Automates a time-consuming reporting task, ensures consistency in communication, and provides a professional-looking deliverable for clients.

### Proposed Endpoint: `GET /api/sites/{id}/export_report/`

- **Description**: This endpoint would generate a comprehensive report by combining data from the planning, budget, and journal modules for a specific site and time period. The generation would likely be an asynchronous task.

- **Query Parameters**:
  - `format`: **(Required)** `pdf` or `csv`.
  - `start_date`: **(Required)** The start date for the report period (e.g., `2024-08-01`).
  - `end_date`: **(Required)** The end date for the report period (e.g., `2024-08-31`).

- **Initial Response (`202 Accepted`)**: The server accepts the request and starts generating the report in the background.
  ```json
  {
      "task_id": "export-job-12345",
      "status": "pending",
      "message": "Report generation has started. You will be notified upon completion."
  }
  ```

- **Follow-up**: A separate endpoint (`GET /api/export-jobs/{task_id}/`) or a webhook/notification system would be used to provide the download link once the report is ready.
