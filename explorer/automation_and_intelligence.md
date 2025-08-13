# Feature Exploration: Automation & Intelligence

This document outlines potential new features focused on automating repetitive tasks and adding intelligent alerts to improve project management efficiency.

---

## 1. Automatic Task Status Updates

- **User Story**: As a site manager, I want the status of my tasks to update automatically based on their dependencies and progress, so I don't have to manually change each one from "not started" to "in progress" or "completed".

- **Value**: Saves significant time, reduces human error, and ensures the project plan always reflects the actual state of work. It makes the GANTT chart a truly dynamic tool.

### Proposed Enhancement: Logic within existing endpoints

- **Description**: This is less about a new endpoint and more about enhancing the existing logic in the `planning` app.
  - When a `Task`'s `progress_percentage` is updated to `100`, its `status` should automatically change to `completed`.
  - When a `Task` is completed, the system should check for any successor tasks (via `TaskDependency`) and, if their prerequisites are now met, automatically change their status from `not_started` to `in_progress`.
  - This logic would be triggered within the `TaskViewSet`'s `update` and `update_progress` methods.

---

## 2. Proactive Budget Variance Alerts

- **User Story**: As a project manager, I want to be notified immediately when a budget line's actual costs exceed its planned budget by a certain threshold, so I can take corrective action before the problem gets worse.

- **Value**: Enables proactive financial management, prevents budget overruns from going unnoticed, and helps maintain project profitability.

### Proposed Endpoint: `POST /api/budget-lines/{id}/create_alert_rule/`

- **Description**: This endpoint would allow a user to create a custom alert rule for a specific budget line.

- **Request Payload**:
  ```json
  {
      "alert_type": "variance_percentage_exceeded",
      "threshold_value": "10.00", // Alert when variance exceeds 10%
      "notify_user_ids": [5, 12] // Users to notify
  }
  ```

- **Backend Logic**: A background task would periodically check these rules. When a rule's condition is met (e.g., `cost_variance_percentage` > `threshold_value`), it would trigger a notification (e.g., via the `ActivityLog` or an email service).

---

## 3. Intelligent Resource Conflict Detection

- **User Story**: As a resource planner, when I try to assign a person to a task, I want the system to instantly warn me if that person is already allocated to another site during the same period, so I can avoid scheduling conflicts.

- **Value**: Prevents over-allocation of personnel, improves planning reliability, and avoids the confusion and delays caused by scheduling mistakes.

### Proposed Enhancement: Real-time validation

- **Description**: This enhances the `ResourceAllocationViewSet`'s `create` and `update` methods.
  - Before saving a new or updated allocation for a `user`, the system would perform the same conflict check as the existing `/api/resource-allocations/conflicts/` action.
  - If a conflict is detected, the API would return a `400 Bad Request` error with a descriptive message.

- **Example Error Response (`400 Bad Request`)**:
  ```json
  {
      "error": "Scheduling Conflict",
      "message": "User Jean Dupont is already allocated to 'Chantier du Centre' from 2024-08-10 to 2024-08-20.",
      "conflicting_allocation_id": 42
  }
  ```
