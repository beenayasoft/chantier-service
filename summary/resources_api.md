# API Documentation: Resources (Allocations, Teams)

This document provides a detailed description of the API endpoints for managing resources, including personnel, equipment, and team compositions.

## Endpoints for Resource Allocations (`/api/resource-allocations/`)

Handled by `resources.views.ResourceAllocationViewSet`.

### 1. List Resource Allocations

- **Method**: `GET`
- **URL**: `/api/resource-allocations/`
- **Description**: Retrieves a paginated list of resource allocations.
- **Response Payload (`200 OK`)**: A list of allocation objects, serialized with `ResourceAllocationListSerializer`.
- **Query Parameters**:
  - `site_id`: Filter by site ID.
  - `task_id`: Filter by task ID.
  - `user_id`: Filter by assigned user ID (for personnel).
  - `resource_type`: Filter by type. Choices: `personnel`, `equipment`, `subcontractor`.
  - `is_active`: Filter by active status (`true` or `false`).

### 2. Create a Resource Allocation

- **Method**: `POST`
- **URL**: `/api/resource-allocations/`
- **Description**: Creates a new resource allocation.
- **Request Payload**: A JSON object with allocation details. The required fields depend on `resource_type`.
  - For `personnel`: `site`, `start_date`, `end_date`, `resource_type`, `user`.
  - For `equipment`: `site`, `start_date`, `end_date`, `resource_type`, `equipment_id`, `equipment_name`.
  ```json
  {
      "site": 1,
      "task": 5, // Optional
      "resource_type": "personnel",
      "user": 12,
      "start_date": "2024-08-01",
      "end_date": "2024-08-15",
      "is_active": true,
      "notes": "Remplacement congés"
  }
  ```
- **Response Payload (`201 Created`)**: The full allocation object.

### 3. Retrieve, Update, Delete an Allocation

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/resource-allocations/{id}/`
- **Description**: Standard CRUD operations for a specific allocation.

### 4. Check for Conflicts (Custom Action)

- **Method**: `GET`
- **URL**: `/api/resource-allocations/conflicts/`
- **Description**: Identifies overlapping allocations for personnel resources.
- **Query Parameters**: Same as the list endpoint.
- **Response (`200 OK`)**: A list of allocations that have scheduling conflicts.
  ```json
  {
      "conflicts": [
          {
              "allocation": { ... },
              "conflicts_with": [ { ... } ]
          }
      ]
  }
  ```

---

## Endpoints for Team Compositions (`/api/team-compositions/`)

Handled by `resources.views.TeamCompositionViewSet`.

### 1. List Team Compositions

- **Method**: `GET`
- **URL**: `/api/team-compositions/`
- **Description**: Retrieves a list of predefined team compositions.
- **Response Payload (`200 OK`)**: A list of team objects, serialized with `TeamCompositionListSerializer`.

### 2. Create a Team Composition

- **Method**: `POST`
- **URL**: `/api/team-compositions/`
- **Description**: Creates a new team composition template.
- **Request Payload**:
  ```json
  {
      "name": "Équipe de maçons",
      "description": "Équipe standard pour les travaux de gros œuvre."
  }
  ```
- **Response Payload (`201 Created`)**: The full team object, including an empty `members_detail` list.

### 3. Retrieve, Update, Delete a Team Composition

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/team-compositions/{id}/`
- **Description**: Standard CRUD operations. The detail view includes a full list of team members.

### 4. Assign Team to Site (Custom Action)

- **Method**: `POST`
- **URL**: `/api/team-compositions/{id}/assign_to_site/`
- **Description**: Creates `ResourceAllocation` records for all members of a team for a given site and period.
- **Request Payload**:
  ```json
  {
      "site_id": 2,
      "start_date": "2024-09-01",
      "end_date": "2024-09-30"
  }
  ```
- **Response (`200 OK`)**: A summary of the created allocations.

---

## Endpoints for Team Members (`/api/team-members/`)

Handled by `resources.views.TeamMemberViewSet`.

### 1. List Team Members

- **Method**: `GET`
- **URL**: `/api/team-members/`
- **Description**: Retrieves a list of team member assignments.
- **Query Parameters**:
  - `team_id`: Filter by team composition ID.
  - `user`: Filter by user ID.
  - `is_leader`: Filter by leader status (`true` or `false`).

### 2. Add a Member to a Team

- **Method**: `POST`
- **URL**: `/api/team-members/`
- **Description**: Adds a user to a team composition with a specific role.
- **Request Payload**:
  ```json
  {
      "team": 1,
      "user": 15,
      "role": "Maçon qualifié",
      "is_leader": false
  }
  ```
- **Response Payload (`201 Created`)**: The full team member object.

### 3. Retrieve, Update, Delete a Team Member

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/team-members/{id}/`
- **Description**: Standard CRUD operations for a specific team member assignment.
