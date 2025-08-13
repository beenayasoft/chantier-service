# Feature Exploration: Core Feature Enhancements

This document outlines potential enhancements to the core application modules (`sites`, `planning`, `budget`) to add more powerful and flexible features.

---

## 1. Site Templates

- **User Story**: As a project setup manager, I want to create a new construction site based on a predefined template, so that all the standard phases, tasks, and budget lines are automatically created for me, saving time and ensuring consistency across similar projects.

- **Value**: Drastically reduces the time required to set up a new project. Enforces company standards and best practices from the start. Simplifies the onboarding of new site managers.

### Proposed Endpoints:

1.  **`GET /api/site-templates/`**: Lists available site templates.
2.  **`POST /api/site-templates/`**: Creates a new template from an existing site.
    - **Request Payload**: `{"source_site_id": 5, "template_name": "Modèle Villa Standard"}`
3.  **`POST /api/sites/create_from_template/`**: Creates a new site using a template.
    - **Request Payload**: `{"template_id": 1, "site_name": "Nouvelle Villa - Lot 23", "site_number": "C2025-12"}`

- **Backend Logic**: When creating from a template, the system would copy all the relevant `Phase`, `Task`, `TaskDependency`, and `BudgetLine` objects from the source site to the new site, resetting progress and actuals.

---

## 2. Task Checklists

- **User Story**: As a team leader, I want to add a detailed checklist of sub-items to a task, so I can track the granular steps required for its completion and ensure nothing is missed.

- **Value**: Provides a much clearer definition of "done" for complex tasks. Improves accountability and allows for more precise progress tracking than a simple percentage.

### Proposed New Model and Endpoint:

- **New Model**: `TaskChecklistItem` with fields like `task` (FK), `description` (str), and `is_completed` (bool).

- **New Endpoint**: `GET, POST /api/tasks/{id}/checklist/`
    - `GET`: Returns the list of checklist items for the task.
    - `POST`: Adds a new item to the checklist.
      - **Request Payload**: `{"description": "Vérifier la plomberie"}`

- **New Endpoint**: `PATCH /api/checklist-items/{item_id}/`
    - Used to mark an item as complete.
    - **Request Payload**: `{"is_completed": true}`

- **Enhancement**: The `Task` model's `progress_percentage` could be automatically calculated based on the completion of its checklist items.

---

## 3. Budget Versioning and Comparison

- **User Story**: As a project manager, I want to save different versions of my budget (e.g., initial, revised after client changes) and be able to compare them, so I can track how the project's financial plan has evolved and justify changes.

- **Value**: Provides a clear audit trail of financial changes. Improves transparency with clients and management. Helps in analyzing the financial impact of scope changes.

### Proposed Endpoints:

1.  **`POST /api/sites/{id}/budget/save_version/`**: Saves the current state of all budget lines for a site as a new, named version.
    - **Request Payload**: `{"version_name": "Budget Initial v1.0"}`

2.  **`GET /api/sites/{id}/budget/versions/`**: Lists all saved budget versions for a site.

3.  **`GET /api/sites/{id}/budget/compare_versions/`**: Compares two versions and shows the differences.
    - **Query Parameters**: `base_version_id=1`, `compare_version_id=2`
    - **Response (`200 OK`)**: A list of budget lines with their costs from both versions and the calculated variance.
      ```json
      [
          {
              "line_name": "Gros Oeuvre",
              "base_cost": "150000.00",
              "compare_cost": "165000.00",
              "variance": "15000.00"
          }
      ]
      ```
