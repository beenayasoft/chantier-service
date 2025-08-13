# API Documentation: Journal (Logs, Photos, Documents, Activity)

This document provides a detailed description of the API endpoints for managing the site journal, which includes daily logs, photos, documents, and an activity feed.

## Endpoints for Journal Entries (`/api/journal-entries/`)

Handled by `journal.views.SiteLogEntryViewSet`.

### 1. List Journal Entries

- **Method**: `GET`
- **URL**: `/api/journal-entries/`
- **Description**: Retrieves a paginated list of daily journal entries for a site.
- **Query Parameters**:
  - `site_id`: **(Required)** Filter by site ID.
  - `author`: Filter by author (user ID).
  - `weather`: Filter by weather conditions (e.g., `sunny`, `rainy`).
  - `date_from`: Filter entries from this date onwards (YYYY-MM-DD).
  - `date_to`: Filter entries up to this date (YYYY-MM-DD).
  - `search`: Text search on `work_performed`, `events_remarks`, and `equipment_used`.

### 2. Create a Journal Entry

- **Method**: `POST`
- **URL**: `/api/journal-entries/`
- **Description**: Creates a new daily journal entry.
- **Request Payload**:
  ```json
  {
      "site": 1,
      "author": 5,
      "entry_date": "2024-07-20",
      "weather": "sunny",
      "work_performed": "Installation des cloisons sèches au RDC.",
      "internal_staff_count": 4,
      "subcontractor_staff_count": 2,
      "temperature_min": 18,
      "temperature_max": 26,
      "events_remarks": "",
      "equipment_used": "",
      "visitors": ""
  }
  ```
- **Response Payload (`201 Created`)**: The full journal entry object, including an empty `photos` list.

### 3. Retrieve, Update, Delete a Journal Entry

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/journal-entries/{id}/`
- **Description**: Standard CRUD operations. The detail view includes a list of associated photos.

---

## Endpoints for Site Photos (`/api/photos/`)

Handled by `journal.views.SitePhotoViewSet`.

### 1. List Photos

- **Method**: `GET`
- **URL**: `/api/photos/`
- **Description**: Retrieves a list of photos.
- **Query Parameters**:
  - `site_id`: Filter photos for a specific site.
  - `log_entry_id`: Filter photos for a specific journal entry.

### 2. Upload a Photo

- **Method**: `POST`
- **URL**: `/api/photos/`
- **Description**: Uploads a new photo and links it to a journal entry. Assumes file upload is handled by a service that provides a `document_id`.
- **Request Payload**:
  ```json
  {
      "log_entry": 15,
      "title": "Détail fissure mur Ouest",
      "document_id": "doc_xyz789",
      "filename": "IMG_20240720_1430.jpg",
      "description": "Photo de la fissure observée sur le mur Ouest.",
      "latitude": 45.764043,
      "longitude": 4.835659
  }
  ```
- **Response Payload (`201 Created`)**: The full photo object.

### 3. Retrieve, Update, Delete a Photo

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/photos/{id}/`

---

## Endpoints for Site Documents (`/api/documents/`)

Handled by `journal.views.SiteDocumentViewSet`.

### 1. List Documents

- **Method**: `GET`
- **URL**: `/api/documents/`
- **Description**: Retrieves a list of documents for a site.
- **Query Parameters**:
  - `site_id`: **(Required)** Filter by site ID.
  - `document_type`: Filter by document type (e.g., `plan`, `contract`).
  - `is_public`: Filter by public visibility (`true` or `false`).
  - `tags`: Comma-separated list of tags to filter by.
  - `search`: Text search on `title`, `description`, and `document_type`.

### 2. Upload a Document

- **Method**: `POST`
- **URL**: `/api/documents/`
- **Description**: Uploads a new document. Assumes file upload is handled by a service that provides a `document_id`.
- **Request Payload**:
  ```json
  {
      "site": 1,
      "title": "Plan électrique v2",
      "document_type": "plan",
      "document_id": "doc_abc123",
      "filename": "plan_elec_v2.pdf",
      "description": "Plan de câblage électrique révisé.",
      "file_size": 234567,
      "is_public": true,
      "tags": ["electricite", "plan"]
  }
  ```
- **Response Payload (`201 Created`)**: The full document object.

### 3. Retrieve, Update, Delete a Document

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/documents/{id}/`

---

## Endpoints for Activity Logs (`/api/activity-logs/`)

Handled by `journal.views.ActivityLogViewSet`.

### 1. List Activity Logs

- **Method**: `GET`
- **URL**: `/api/activity-logs/`
- **Description**: Retrieves a list of all activities.
- **Query Parameters**:
  - `site_id`: Filter by site ID.
  - `activity_type`: Filter by activity type.
  - `user`: Filter by user ID.
  - `is_important` / `important_only`: Filter for important logs (`true`).

### 2. Get Activity Feed (Custom Action)

- **Method**: `GET`
- **URL**: `/api/activity-logs/feed/`
- **Description**: Retrieves the last 20 activity logs for a site, ideal for a dashboard feed.
- **Query Parameters**:
  - `site_id`: **(Required)** The ID of the site.
- **Response (`200 OK`)**: A list of the latest 20 activities.

### 3. Create an Activity Log

- **Method**: `POST`
- **URL**: `/api/activity-logs/`
- **Description**: Creates a new activity log entry. This is typically done programmatically by other services when an important event occurs.
- **Request Payload**:
  ```json
  {
      "site": 1,
      "activity_type": "task_completed",
      "title": "Tâche terminée : Fondations",
      "description": "La tâche 'Fondations' a été marquée comme terminée par Jean Dupont.",
      "related_object_type": "task",
      "related_object_id": "25",
      "is_important": false
  }
  ```
- **Response Payload (`201 Created`)**: The full activity log object.

### 4. Retrieve, Update, Delete an Activity Log

- **Methods**: `GET`, `PUT`, `PATCH`, `DELETE`
- **URL**: `/api/activity-logs/{id}/`
