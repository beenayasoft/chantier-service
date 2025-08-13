# API Documentation: Sites & Site Members

This document provides a detailed description of the API endpoints for managing construction sites (`Site`) and their members (`SiteMember`).

## User Management Prerequisites

Before working with sites, you need to understand how users are managed in the system:

### Getting User IDs

User IDs referenced in `project_manager`, `site_supervisor`, and `user` fields come from Django's built-in User model. To get available users:

**List all users:**
```http
GET /api/users/
```

**Example response:**
```json
[
    {
        "id": 1,
        "username": "jean.martin",
        "first_name": "Jean",
        "last_name": "Martin",
        "email": "jean.martin@example.com",
        "is_active": true
    },
    {
        "id": 2,
        "username": "marie.dubois", 
        "first_name": "Marie",
        "last_name": "Dubois",
        "email": "marie.dubois@example.com",
        "is_active": true
    }
]
```

**Create a new user (if needed):**
```http
POST /api/users/
{
    "username": "nouveau.utilisateur",
    "first_name": "Nouveau",
    "last_name": "Utilisateur",
    "email": "nouveau.utilisateur@example.com",
    "password": "mot_de_passe_temporaire"
}
```

### User Roles in Sites

- **`project_manager`**: Usually a "Conducteur de travaux" - oversees the entire project
- **`site_supervisor`**: Usually a "Chef de chantier" - manages day-to-day site operations  
- **Site members**: Various roles like "Ouvrier", "Électricien", "Maçon", etc.

## Models Overview

### Site Model Fields
- `id`: Auto-generated primary key
- `name`: CharField (max 200 chars) - Site name
- `number`: CharField (max 50 chars, unique) - Site number
- `description`: TextField (optional) - Site description
- `address`: TextField - Site address
- `client_id`: CharField (max 50 chars) - External client reference
- `source_opportunity_id`: CharField (max 50 chars, optional) - Source opportunity reference
- `status`: CharField - Status choices: `planning`, `in_progress`, `on_hold`, `completed`, `cancelled`
- `planned_start_date`: DateField - Planned start date
- `planned_end_date`: DateField - Planned end date
- `actual_start_date`: DateField (optional) - Actual start date
- `actual_end_date`: DateField (optional) - Actual end date
- `project_manager`: ForeignKey to User (optional) - Project manager
- `site_supervisor`: ForeignKey to User (optional) - Site supervisor
- `overall_progress`: DecimalField (5,2) - Progress percentage (0-100)
- `created_at`: Auto-generated creation timestamp
- `updated_at`: Auto-generated update timestamp

### SiteMember Model Fields
- `id`: Auto-generated primary key
- `site`: ForeignKey to Site
- `user`: ForeignKey to User
- `role`: CharField (max 100 chars) - Member role
- `is_active`: BooleanField - Active status
- `start_date`: DateField - Assignment start date
- `end_date`: DateField (optional) - Assignment end date
- `created_at`: Auto-generated creation timestamp

## Endpoints for Sites (`/api/sites/`)

Handled by `sites.views.SiteViewSet`.

### 1. List Sites

- **Method**: `GET`
- **URL**: `/api/sites/`
- **Description**: Retrieves a paginated list of all construction sites.
- **Serializer**: `SiteListSerializer` (limited fields for performance)
- **Response Payload (`200 OK`)**: A list of site objects with limited fields.
  ```json
  {
      "count": 1,
      "next": null,
      "previous": null,
      "results": [
          {
              "id": 1,
              "number": "CHANT-001",
              "name": "Rénovation Façade",
              "client_id": "CLI-456",
              "status": "in_progress",
              "planned_start_date": "2024-01-10",
              "planned_end_date": "2024-09-20",
              "progress_percentage": "50.00"
          }
      ]
  }
  ```
- **Query Parameters**:
  - `status`: Filter by site status. E.g., `?status=in_progress`. Choices: `planning`, `in_progress`, `on_hold`, `completed`, `cancelled`.
  - `client_id`: Filter by the client's ID. E.g., `?client_id=CLI-456`.
  - `search`: Text search on `number`, `name`, `client_name`, and `address`. E.g., `?search=Rénovation`.
  - `ordering`: Sort the results. E.g., `?ordering=planned_start_date`. Choices: `created_at`, `start_date`, `end_date`, `number`.

### 2. Create a Site

- **Method**: `POST`
- **URL**: `/api/sites/`
- **Description**: Creates a new construction site.
- **Serializer**: `SiteSerializer`
- **Request Payload**: A JSON object with site details.
  ```json
  {
      "name": "Nouveau Chantier",
      "number": "CHANT-002",
      "description": "Description du nouveau chantier.",
      "address": "123 Rue du Test, 75001 Paris",
      "client_id": "CLI-789",
      "source_opportunity_id": "OPP-456",
      "planned_start_date": "2025-01-01",
      "planned_end_date": "2025-06-01",
      "status": "planning",
      "project_manager": 1,
      "site_supervisor": 2,
      "overall_progress": "0.00"
  }
  ```
- **Response Payload (`201 Created`)**: The full site object, serialized with `SiteSerializer`.

### 3. Retrieve a Site

- **Method**: `GET`
- **URL**: `/api/sites/{id}/`
- **Description**: Retrieves the details of a specific site.
- **Serializer**: `SiteSerializer` (all fields)
- **Response Payload (`200 OK`)**: The full site object.
  ```json
  {
      "id": 1,
      "number": "CHANT-001",
      "name": "Rénovation Façade",
      "description": "Rénovation complète de la façade du bâtiment",
      "address": "15 Rue de la Paix, 75001 Paris",
      "client_id": "CLI-456",
      "source_opportunity_id": "OPP-123",
      "status": "in_progress",
      "planned_start_date": "2024-01-10",
      "planned_end_date": "2024-09-20",
      "actual_start_date": "2024-01-15",
      "actual_end_date": null,
      "overall_progress": "50.00",
      "progress_percentage": "50.00",
      "project_manager": 1,
      "site_supervisor": 2,
      "created_at": "2024-01-01T10:00:00Z",
      "updated_at": "2024-06-01T15:30:00Z"
  }
  ```

### 4. Update a Site (Full & Partial)

- **Method**: `PUT` (full update), `PATCH` (partial update)
- **URL**: `/api/sites/{id}/`
- **Description**: Updates a site's details.
- **Serializer**: `SiteSerializer`
- **Request Payload**: A JSON object with the fields to update.
- **Response Payload (`200 OK`)**: The updated full site object.

### 5. Delete a Site

- **Method**: `DELETE`
- **URL**: `/api/sites/{id}/`
- **Description**: Deletes a site.
- **Response (`204 No Content`)**: Empty response on success.

### 6. Get Site Cockpit (Custom Action)

- **Method**: `GET`
- **URL**: `/api/sites/{id}/cockpit/`
- **Description**: Retrieves a summary and KPIs for a specific site.
- **Response Payload (`200 OK`)**:
  ```json
  {
      "site": {
          "id": 1,
          "number": "CHANT-001",
          "name": "Rénovation Façade",
          "description": "...",
          "address": "...",
          "client_id": "CLI-456",
          "source_opportunity_id": "OPP-123",
          "status": "in_progress",
          "planned_start_date": "2024-01-10",
          "planned_end_date": "2024-09-20",
          "actual_start_date": "2024-01-15",
          "actual_end_date": null,
          "overall_progress": "50.00",
          "progress_percentage": "50.00",
          "project_manager": 1,
          "site_supervisor": 2,
          "created_at": "...",
          "updated_at": "..."
      },
      "kpis": {
          "budget_utilization": 0.0,
          "time_progress": 60.5,
          "task_completion": 50.00,
          "days_remaining": 120
      }
  }
  ```

**KPI Calculations**:
- `budget_utilization`: Currently returns 0.0 (placeholder for budget integration)
- `time_progress`: Calculated based on elapsed days vs total planned days
- `task_completion`: Returns the `overall_progress` value
- `days_remaining`: Days between today and `planned_end_date`

---

## Endpoints for Site Members (`/api/site-members/`)

Handled by `sites.views.SiteMemberViewSet`.

### 1. List Site Members

- **Method**: `GET`
- **URL**: `/api/site-members/`
- **Description**: Retrieves a list of all members across all sites.
- **Serializer**: `SiteMemberSerializer`
- **Response Payload (`200 OK`)**: A list of site member objects.
  ```json
  [
      {
          "id": 1,
          "site": 1,
          "user": 5,
          "user_full_name": "Jean Dupont",
          "role": "Chef de chantier",
          "is_active": true,
          "start_date": "2024-01-15",
          "end_date": null,
          "created_at": "2024-01-01T10:00:00Z"
      }
  ]
  ```
- **Query Parameters**:
  - `site`: Filter by site ID. E.g., `?site=1`.
  - `role`: Filter by role. E.g., `?role=Ouvrier`.
  - `is_active`: Filter by active status. E.g., `?is_active=true`.
  - `site_id`: Alternative filter for site ID. E.g., `?site_id=1`.

### 2. Create a Site Member

- **Method**: `POST`
- **URL**: `/api/site-members/`
- **Description**: Assigns a user to a site with a specific role.
- **Serializer**: `SiteMemberSerializer`
- **Request Payload**:
  ```json
  {
      "site": 1,
      "user": 10,
      "role": "Électricien",
      "is_active": true,
      "start_date": "2024-03-01",
      "end_date": null
  }
  ```
- **Response Payload (`201 Created`)**: The full site member object.

### 3. Retrieve a Site Member

- **Method**: `GET`
- **URL**: `/api/site-members/{id}/`
- **Description**: Retrieves details of a specific site member assignment.
- **Serializer**: `SiteMemberSerializer`
- **Response (`200 OK`)**: The site member object with all fields.

### 4. Update a Site Member (Full & Partial)

- **Method**: `PUT` (full update), `PATCH` (partial update)
- **URL**: `/api/site-members/{id}/`
- **Description**: Updates a site member assignment.
- **Serializer**: `SiteMemberSerializer`
- **Response (`200 OK`)**: The updated site member object.

### 5. Delete a Site Member

- **Method**: `DELETE`
- **URL**: `/api/site-members/{id}/`
- **Description**: Removes a site member assignment.
- **Response (`204 No Content`)**: Empty response on success.

---

## Practical Example: Creating a Complete Site

Here's a step-by-step example showing how to create a site with team members:

### Step 1: Get available users
```http
GET /api/users/
```

### Step 2: Create the site
```http
POST /api/sites/
{
    "name": "Rénovation Immeuble Haussmann",
    "number": "CHANT-2024-001", 
    "description": "Rénovation complète d'un immeuble haussmannien du 8ème arrondissement",
    "address": "45 Avenue des Champs-Élysées, 75008 Paris",
    "client_id": "CLI-789",
    "source_opportunity_id": "OPP-456",
    "planned_start_date": "2024-03-01",
    "planned_end_date": "2024-12-31",
    "status": "planning",
    "project_manager": 1,    // Jean Martin (from step 1)
    "site_supervisor": 2,    // Marie Dubois (from step 1)
    "overall_progress": "0.00"
}
```

### Step 3: Add team members to the site
```http
POST /api/site-members/
{
    "site": 1,              // Site ID from step 2 response
    "user": 3,              // Another user ID from step 1
    "role": "Électricien",
    "is_active": true,
    "start_date": "2024-03-01",
    "end_date": null
}
```

### Step 4: Add more team members as needed
```http
POST /api/site-members/
{
    "site": 1,
    "user": 4,
    "role": "Maçon",
    "is_active": true,
    "start_date": "2024-03-01",
    "end_date": "2024-06-30"   // Fixed-term assignment
}
```

### Step 5: Get the complete site information
```http
GET /api/sites/1/
```

This will return the full site with all details, and you can then get the site members:

```http
GET /api/site-members/?site_id=1
```

---

## Notes

- All endpoints support tenant-aware queries (inherited from `TenantAwareModel`)
- The `progress_percentage` field in responses is an alias for `overall_progress`
- The `user_full_name` field in SiteMember responses is computed from the user's full name or username
- Site members have a unique constraint on `(site, user, role)` combination
- Search functionality uses case-insensitive partial matching on specified fields