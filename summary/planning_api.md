# API Documentation: Planning (Phases, Tasks, Dependencies)

This document provides a detailed description of the API endpoints for managing the planning module, which includes phases, tasks, and their dependencies.

## Endpoints for Phases (`/api/phases/`)

Handled by `planning.views.PhaseViewSet`.

### 1. List Phases

- **Method**: `GET`
- **URL**: `/api/phases/`
- **Description**: Retrieves a paginated list of all phases for a site.
- **Response Payload (`200 OK`)**: A list of phase objects, serialized with `PhaseListSerializer`.
  ```json
  {
      "count": 1,
      "next": null,
      "previous": null,
      "results": [
          {
              "id": 1,
              "site": 1,
              "name": "Gros Œuvre",
              "status": "in_progress",
              "start_date": "2024-02-01",
              "end_date": "2024-04-30",
              "progress_percentage": "30.00",
              "order": 1,
              "tasks_count": 10,
              "completed_tasks": 2
          }
      ]
  }
  ```
- **Query Parameters**:
  - `site_id`: **(Required)** Filter by site ID. E.g., `?site_id=1`.
  - `status`: Filter by phase status. E.g., `?status=in_progress`. Choices: `not_started`, `in_progress`, `completed`, `on_hold`, `cancelled`.
  - `ordering`: Sort the results. E.g., `?ordering=order`. Choices: `order`, `planned_start_date`, `planned_end_date`.

### 2. Create a Phase

- **Method**: `POST`
- **URL**: `/api/phases/`
- **Description**: Creates a new phase for a site.
- **Request Payload**: A JSON object with phase details, based on `PhaseSerializer`.
  ```json
  {
      "site": 1,
      "name": "Second Œuvre",
      "planned_start_date": "2024-05-01",
      "planned_end_date": "2024-07-31",
      "order": 2
  }
  ```
- **Response Payload (`201 Created`)**: The full phase object, including an empty `tasks` list.

### 3. Retrieve, Update, Delete a Phase

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/phases/{id}/`
- **Description**: Standard CRUD operations for a specific phase.
- **Response (`GET`)**: The full phase object, serialized with `PhaseSerializer`, including a list of its associated tasks.

### 4. Reorder Phases (Custom Action)

- **Method**: `POST`
- **URL**: `/api/phases/reorder/`
- **Description**: Updates the `order` field for multiple phases at once.
- **Request Payload**:
  ```json
  {
      "phases": [
          { "id": 1, "order": 2 },
          { "id": 2, "order": 1 }
      ]
  }
  ```
- **Response (`200 OK`)**: `{"status": "success"}`

---

## Endpoints for Tasks (`/api/tasks/`)

Handled by `planning.views.TaskViewSet`.

### 1. List Tasks

- **Method**: `GET`
- **URL**: `/api/tasks/`
- **Description**: Retrieves a list of tasks, filterable by site or phase.
- **Response Payload (`200 OK`)**: A list of task objects, serialized with `TaskListSerializer`.
- **Query Parameters**:
  - `site_id`: Filter by site ID. E.g., `?site_id=1`.
  - `phase_id`: Filter by phase ID. E.g., `?phase_id=1`.
  - `status`: Filter by task status. E.g., `?status=in_progress`.
  - `priority`: Filter by priority. E.g., `?priority=high`.
  - `assigned_user`: Filter by assigned user ID. E.g., `?assigned_user=5`.
  - `search`: Text search on `name` and `description`.

### 2. Create a Task

- **Method**: `POST`
- **URL**: `/api/tasks/`
- **Description**: Creates a new task within a phase.
- **Request Payload**: A JSON object with task details, based on `TaskSerializer`.
  ```json
  {
      "phase": 1,
      "name": "Pose des fenêtres",
      "planned_start_date": "2024-05-10",
      "planned_end_date": "2024-05-15",
      "priority": "medium"
  }
  ```
- **Response Payload (`201 Created`)**: The full task object.

### 3. Retrieve, Update, Delete a Task

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/tasks/{id}/`
- **Description**: Standard CRUD operations for a specific task.

### 4. Update Task Progress (Custom Action)

- **Method**: `PATCH`
- **URL**: `/api/tasks/{id}/update_progress/`
- **Description**: Updates the progress percentage of a task. Automatically updates the task `status` based on the progress.
- **Request Payload**:
  ```json
  {
      "progress_percentage": 50
  }
  ```
- **Response (`200 OK`)**: The updated task object.

---

## Endpoints for Task Dependencies (`/api/task-dependencies/`)

Handled by `planning.views.TaskDependencyViewSet`.

### 1. List Task Dependencies

- **Method**: `GET`
- **URL**: `/api/task-dependencies/`
- **Description**: Retrieves a list of task dependencies.
- **Query Parameters**:
  - `site_id`: Filter dependencies for a specific site.
  - `predecessor`: Filter by predecessor task ID.
  - `successor`: Filter by successor task ID.
  - `dependency_type`: Filter by type (e.g., `finish_to_start`).

### 2. Create a Task Dependency

- **Method**: `POST`
- **URL**: `/api/task-dependencies/`
- **Description**: Creates a dependency between two tasks.
- **Request Payload**:
  ```json
  {
      "predecessor": 10,
      "successor": 11,
      "dependency_type": "finish_to_start",
      "lag_days": 2
  }
  ```
- **Response Payload (`201 Created`)**: The full dependency object.

### 3. Retrieve, Update, Delete a Task Dependency

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/task-dependencies/{id}/`
- **Description**: Standard CRUD operations for a specific dependency.
