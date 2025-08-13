"""
Generate Postman collection for testing all API endpoints.
This script creates a comprehensive Postman collection with pre-configured requests
for all endpoints across the three tenant environments.
"""

import json
from datetime import date, timedelta


def generate_postman_collection():
    """Generate complete Postman collection for chantier-service API."""
    
    collection = {
        "info": {
            "name": "Chantier Service API - Multi-Tenant Tests",
            "description": "Comprehensive API testing for construction site management service",
            "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
            "_postman_id": "chantier-service-api-tests",
            "version": {
                "major": 1,
                "minor": 0,
                "patch": 0
            }
        },
        "auth": {
            "type": "bearer",
            "bearer": [
                {
                    "key": "token",
                    "value": "{{auth_token}}",
                    "type": "string"
                }
            ]
        },
        "variable": [
            {
                "key": "base_url",
                "value": "http://localhost:8000",
                "type": "string"
            },
            {
                "key": "small_company_url",
                "value": "http://small-company.beenaya.app:8000",
                "type": "string"
            },
            {
                "key": "medium_company_url",
                "value": "http://medium-company.beenaya.app:8000",
                "type": "string"
            },
            {
                "key": "large_company_url",
                "value": "http://large-company.beenaya.app:8000",
                "type": "string"
            },
            {
                "key": "auth_token",
                "value": "",
                "type": "string"
            },
            {
                "key": "site_id",
                "value": "",
                "type": "string"
            },
            {
                "key": "phase_id",
                "value": "",
                "type": "string"
            },
            {
                "key": "task_id",
                "value": "",
                "type": "string"
            }
        ],
        "item": []
    }
    
    # Add authentication folder
    auth_folder = create_auth_folder()
    collection["item"].append(auth_folder)
    
    # Add API endpoint folders
    collection["item"].append(create_sites_folder())
    collection["item"].append(create_planning_folder())
    collection["item"].append(create_budget_folder())
    collection["item"].append(create_resources_folder())
    collection["item"].append(create_journal_folder())
    
    # Add tenant-specific testing scenarios
    collection["item"].append(create_tenant_scenarios_folder())
    
    return collection


def create_auth_folder():
    """Create authentication requests folder."""
    return {
        "name": "🔐 Authentication",
        "description": "Authentication endpoints for all tenants",
        "item": [
            {
                "name": "Get Token - Small Company",
                "request": {
                    "method": "POST",
                    "header": [
                        {
                            "key": "Content-Type",
                            "value": "application/json"
                        }
                    ],
                    "body": {
                        "mode": "raw",
                        "raw": json.dumps({
                            "username": "manager",
                            "password": "testpass123"
                        })
                    },
                    "url": {
                        "raw": "{{small_company_url}}/api/auth/token/",
                        "host": ["{{small_company_url}}"],
                        "path": ["api", "auth", "token", ""]
                    }
                },
                "event": [
                    {
                        "listen": "test",
                        "script": {
                            "exec": [
                                "if (pm.response.code === 200) {",
                                "    var jsonData = pm.response.json();",
                                "    pm.collectionVariables.set('auth_token', jsonData.token);",
                                "}"
                            ]
                        }
                    }
                ]
            },
            {
                "name": "Get Token - Medium Company",
                "request": {
                    "method": "POST",
                    "header": [
                        {
                            "key": "Content-Type",
                            "value": "application/json"
                        }
                    ],
                    "body": {
                        "mode": "raw",
                        "raw": json.dumps({
                            "username": "project_manager",
                            "password": "testpass123"
                        })
                    },
                    "url": {
                        "raw": "{{medium_company_url}}/api/auth/token/",
                        "host": ["{{medium_company_url}}"],
                        "path": ["api", "auth", "token", ""]
                    }
                }
            },
            {
                "name": "Get Token - Large Company",
                "request": {
                    "method": "POST",
                    "header": [
                        {
                            "key": "Content-Type",
                            "value": "application/json"
                        }
                    ],
                    "body": {
                        "mode": "raw",
                        "raw": json.dumps({
                            "username": "site_supervisor",
                            "password": "testpass123"
                        })
                    },
                    "url": {
                        "raw": "{{large_company_url}}/api/auth/token/",
                        "host": ["{{large_company_url}}"],
                        "path": ["api", "auth", "token", ""]
                    }
                }
            }
        ]
    }


def create_sites_folder():
    """Create sites API requests folder."""
    return {
        "name": "🏗️ Sites Management",
        "description": "Construction sites CRUD operations and cockpit views",
        "item": [
            {
                "name": "List All Sites",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/sites/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "sites", ""]
                    }
                },
                "event": [
                    {
                        "listen": "test",
                        "script": {
                            "exec": [
                                "pm.test('Status code is 200', function () {",
                                "    pm.response.to.have.status(200);",
                                "});",
                                "",
                                "pm.test('Response has results', function () {",
                                "    var jsonData = pm.response.json();",
                                "    pm.expect(jsonData).to.have.property('results');",
                                "});",
                                "",
                                "// Store first site ID for subsequent requests",
                                "if (pm.response.code === 200) {",
                                "    var jsonData = pm.response.json();",
                                "    if (jsonData.results && jsonData.results.length > 0) {",
                                "        pm.collectionVariables.set('site_id', jsonData.results[0].id);",
                                "    }",
                                "}"
                            ]
                        }
                    }
                ]
            },
            {
                "name": "Get Site Details",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/sites/{{site_id}}/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "sites", "{{site_id}}", ""]
                    }
                },
                "event": [
                    {
                        "listen": "test",
                        "script": {
                            "exec": [
                                "pm.test('Status code is 200', function () {",
                                "    pm.response.to.have.status(200);",
                                "});",
                                "",
                                "pm.test('Response has site details', function () {",
                                "    var jsonData = pm.response.json();",
                                "    pm.expect(jsonData).to.have.property('id');",
                                "    pm.expect(jsonData).to.have.property('name');",
                                "    pm.expect(jsonData).to.have.property('status');",
                                "});"
                            ]
                        }
                    }
                ]
            },
            {
                "name": "Create New Site",
                "request": {
                    "method": "POST",
                    "header": [
                        {
                            "key": "Content-Type",
                            "value": "application/json"
                        }
                    ],
                    "body": {
                        "mode": "raw",
                        "raw": json.dumps({
                            "number": "API-TEST-2024-001",
                            "name": "Site créé via API Postman",
                            "description": "Site de test créé automatiquement",
                            "address": "123 Rue de Test, 75001 Paris",
                            "client_id": "postman_client_001",
                            "client_name": "Client Test Postman",
                            "status": "planned",
                            "start_date": (date.today() + timedelta(days=30)).isoformat(),
                            "end_date": (date.today() + timedelta(days=120)).isoformat()
                        })
                    },
                    "url": {
                        "raw": "{{base_url}}/api/sites/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "sites", ""]
                    }
                },
                "event": [
                    {
                        "listen": "test",
                        "script": {
                            "exec": [
                                "pm.test('Status code is 201', function () {",
                                "    pm.response.to.have.status(201);",
                                "});",
                                "",
                                "pm.test('Site created successfully', function () {",
                                "    var jsonData = pm.response.json();",
                                "    pm.expect(jsonData.name).to.eql('Site créé via API Postman');",
                                "});"
                            ]
                        }
                    }
                ]
            },
            {
                "name": "Site Cockpit View",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/sites/{{site_id}}/cockpit/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "sites", "{{site_id}}", "cockpit", ""]
                    }
                },
                "event": [
                    {
                        "listen": "test",
                        "script": {
                            "exec": [
                                "pm.test('Status code is 200', function () {",
                                "    pm.response.to.have.status(200);",
                                "});",
                                "",
                                "pm.test('Cockpit has KPIs', function () {",
                                "    var jsonData = pm.response.json();",
                                "    pm.expect(jsonData).to.have.property('kpis');",
                                "    pm.expect(jsonData.kpis).to.have.property('budget_utilization');",
                                "});"
                            ]
                        }
                    }
                ]
            },
            {
                "name": "Filter Sites by Status",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/sites/?status=in_progress",
                        "host": ["{{base_url}}"],
                        "path": ["api", "sites", ""],
                        "query": [
                            {
                                "key": "status",
                                "value": "in_progress"
                            }
                        ]
                    }
                }
            },
            {
                "name": "Search Sites",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/sites/?search=renovation",
                        "host": ["{{base_url}}"],
                        "path": ["api", "sites", ""],
                        "query": [
                            {
                                "key": "search",
                                "value": "renovation"
                            }
                        ]
                    }
                }
            }
        ]
    }


def create_planning_folder():
    """Create planning API requests folder."""
    return {
        "name": "📋 Planning Management",
        "description": "Phases, tasks, and dependencies management",
        "item": [
            {
                "name": "List Phases",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/phases/?site_id={{site_id}}",
                        "host": ["{{base_url}}"],
                        "path": ["api", "phases", ""],
                        "query": [
                            {
                                "key": "site_id",
                                "value": "{{site_id}}"
                            }
                        ]
                    }
                },
                "event": [
                    {
                        "listen": "test",
                        "script": {
                            "exec": [
                                "if (pm.response.code === 200) {",
                                "    var jsonData = pm.response.json();",
                                "    if (jsonData.results && jsonData.results.length > 0) {",
                                "        pm.collectionVariables.set('phase_id', jsonData.results[0].id);",
                                "    }",
                                "}"
                            ]
                        }
                    }
                ]
            },
            {
                "name": "List Tasks",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/tasks/?phase_id={{phase_id}}",
                        "host": ["{{base_url}}"],
                        "path": ["api", "tasks", ""],
                        "query": [
                            {
                                "key": "phase_id",
                                "value": "{{phase_id}}"
                            }
                        ]
                    }
                },
                "event": [
                    {
                        "listen": "test",
                        "script": {
                            "exec": [
                                "if (pm.response.code === 200) {",
                                "    var jsonData = pm.response.json();",
                                "    if (jsonData.results && jsonData.results.length > 0) {",
                                "        pm.collectionVariables.set('task_id', jsonData.results[0].id);",
                                "    }",
                                "}"
                            ]
                        }
                    }
                ]
            },
            {
                "name": "Update Task Progress",
                "request": {
                    "method": "PATCH",
                    "header": [
                        {
                            "key": "Content-Type",
                            "value": "application/json"
                        }
                    ],
                    "body": {
                        "mode": "raw",
                        "raw": json.dumps({
                            "progress_percentage": 85
                        })
                    },
                    "url": {
                        "raw": "{{base_url}}/api/tasks/{{task_id}}/update_progress/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "tasks", "{{task_id}}", "update_progress", ""]
                    }
                }
            },
            {
                "name": "Create Task Dependency",
                "request": {
                    "method": "POST",
                    "header": [
                        {
                            "key": "Content-Type",
                            "value": "application/json"
                        }
                    ],
                    "body": {
                        "mode": "raw",
                        "raw": json.dumps({
                            "predecessor": "{{task_id}}",
                            "successor": "{{task_id}}",
                            "dependency_type": "finish_to_start",
                            "lag_days": 1
                        })
                    },
                    "url": {
                        "raw": "{{base_url}}/api/task-dependencies/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "task-dependencies", ""]
                    }
                }
            }
        ]
    }


def create_budget_folder():
    """Create budget API requests folder."""
    return {
        "name": "💰 Budget Management",
        "description": "Budget lines, expenses, and financial tracking",
        "item": [
            {
                "name": "Budget Summary",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/budget-lines/summary/?site_id={{site_id}}",
                        "host": ["{{base_url}}"],
                        "path": ["api", "budget-lines", "summary", ""],
                        "query": [
                            {
                                "key": "site_id",
                                "value": "{{site_id}}"
                            }
                        ]
                    }
                }
            },
            {
                "name": "List Budget Lines",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/budget-lines/?site_id={{site_id}}",
                        "host": ["{{base_url}}"],
                        "path": ["api", "budget-lines", ""],
                        "query": [
                            {
                                "key": "site_id",
                                "value": "{{site_id}}"
                            }
                        ]
                    }
                }
            },
            {
                "name": "List Expenses",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/expenses/?site_id={{site_id}}",
                        "host": ["{{base_url}}"],
                        "path": ["api", "expenses", ""],
                        "query": [
                            {
                                "key": "site_id",
                                "value": "{{site_id}}"
                            }
                        ]
                    }
                }
            },
            {
                "name": "Create Expense",
                "request": {
                    "method": "POST",
                    "header": [
                        {
                            "key": "Content-Type",
                            "value": "application/json"
                        }
                    ],
                    "body": {
                        "mode": "raw",
                        "raw": json.dumps({
                            "site": "{{site_id}}",
                            "description": "Dépense test via API",
                            "amount": 1250.00,
                            "expense_date": date.today().isoformat(),
                            "expense_type": "materials",
                            "supplier": "Fournisseur Test",
                            "invoice_reference": "API-TEST-001"
                        })
                    },
                    "url": {
                        "raw": "{{base_url}}/api/expenses/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "expenses", ""]
                    }
                }
            }
        ]
    }


def create_resources_folder():
    """Create resources API requests folder."""
    return {
        "name": "👥 Resource Management",
        "description": "Personnel, equipment, and team allocations",
        "item": [
            {
                "name": "List Resource Allocations",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/resource-allocations/?site_id={{site_id}}",
                        "host": ["{{base_url}}"],
                        "path": ["api", "resource-allocations", ""],
                        "query": [
                            {
                                "key": "site_id",
                                "value": "{{site_id}}"
                            }
                        ]
                    }
                }
            },
            {
                "name": "Check Resource Conflicts",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/resource-allocations/conflicts/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "resource-allocations", "conflicts", ""]
                    }
                }
            },
            {
                "name": "List Team Compositions",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/team-compositions/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "team-compositions", ""]
                    }
                }
            }
        ]
    }


def create_journal_folder():
    """Create journal API requests folder."""
    return {
        "name": "📔 Site Journal",
        "description": "Daily logs, photos, documents, and activity tracking",
        "item": [
            {
                "name": "List Journal Entries",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/site-log-entries/?site_id={{site_id}}",
                        "host": ["{{base_url}}"],
                        "path": ["api", "site-log-entries", ""],
                        "query": [
                            {
                                "key": "site_id",
                                "value": "{{site_id}}"
                            }
                        ]
                    }
                }
            },
            {
                "name": "Create Journal Entry",
                "request": {
                    "method": "POST",
                    "header": [
                        {
                            "key": "Content-Type",
                            "value": "application/json"
                        }
                    ],
                    "body": {
                        "mode": "raw",
                        "raw": json.dumps({
                            "site": "{{site_id}}",
                            "entry_date": date.today().isoformat(),
                            "weather": "sunny",
                            "temperature_min": 18,
                            "temperature_max": 25,
                            "internal_staff_count": 5,
                            "subcontractor_staff_count": 2,
                            "work_performed": "Travaux de test créés via API Postman",
                            "events_remarks": "Entrée créée pour test API",
                            "equipment_used": "Équipement standard"
                        })
                    },
                    "url": {
                        "raw": "{{base_url}}/api/site-log-entries/",
                        "host": ["{{base_url}}"],
                        "path": ["api", "site-log-entries", ""]
                    }
                }
            },
            {
                "name": "Activity Feed",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/activity-logs/feed/?site_id={{site_id}}",
                        "host": ["{{base_url}}"],
                        "path": ["api", "activity-logs", "feed", ""],
                        "query": [
                            {
                                "key": "site_id",
                                "value": "{{site_id}}"
                            }
                        ]
                    }
                }
            },
            {
                "name": "List Site Documents",
                "request": {
                    "method": "GET",
                    "url": {
                        "raw": "{{base_url}}/api/site-documents/?site_id={{site_id}}",
                        "host": ["{{base_url}}"],
                        "path": ["api", "site-documents", ""],
                        "query": [
                            {
                                "key": "site_id",
                                "value": "{{site_id}}"
                            }
                        ]
                    }
                }
            }
        ]
    }


def create_tenant_scenarios_folder():
    """Create tenant-specific testing scenarios."""
    return {
        "name": "🏢 Multi-Tenant Scenarios",
        "description": "Comprehensive testing scenarios for each tenant type",
        "item": [
            {
                "name": "Small Company - Complete Workflow",
                "item": [
                    {
                        "name": "1. Get Small Company Sites",
                        "request": {
                            "method": "GET",
                            "url": {
                                "raw": "{{small_company_url}}/api/sites/",
                                "host": ["{{small_company_url}}"],
                                "path": ["api", "sites", ""]
                            }
                        }
                    },
                    {
                        "name": "2. Check Apartment Renovation Progress",
                        "request": {
                            "method": "GET",
                            "url": {
                                "raw": "{{small_company_url}}/api/sites/1/cockpit/",
                                "host": ["{{small_company_url}}"],
                                "path": ["api", "sites", "1", "cockpit", ""]
                            }
                        }
                    }
                ]
            },
            {
                "name": "Medium Company - Resource Management",
                "item": [
                    {
                        "name": "1. Check Resource Conflicts",
                        "request": {
                            "method": "GET",
                            "url": {
                                "raw": "{{medium_company_url}}/api/resource-allocations/conflicts/",
                                "host": ["{{medium_company_url}}"],
                                "path": ["api", "resource-allocations", "conflicts", ""]
                            }
                        }
                    },
                    {
                        "name": "2. List Team Compositions",
                        "request": {
                            "method": "GET",
                            "url": {
                                "raw": "{{medium_company_url}}/api/team-compositions/",
                                "host": ["{{medium_company_url}}"],
                                "path": ["api", "team-compositions", ""]
                            }
                        }
                    }
                ]
            },
            {
                "name": "Large Company - Comprehensive Data",
                "item": [
                    {
                        "name": "1. Bridge Project Journal",
                        "request": {
                            "method": "GET",
                            "url": {
                                "raw": "{{large_company_url}}/api/site-log-entries/?site_id=1",
                                "host": ["{{large_company_url}}"],
                                "path": ["api", "site-log-entries", ""],
                                "query": [
                                    {
                                        "key": "site_id",
                                        "value": "1"
                                    }
                                ]
                            }
                        }
                    },
                    {
                        "name": "2. Shopping Center Budget",
                        "request": {
                            "method": "GET",
                            "url": {
                                "raw": "{{large_company_url}}/api/budget-lines/summary/?site_id=2",
                                "host": ["{{large_company_url}}"],
                                "path": ["api", "budget-lines", "summary", ""],
                                "query": [
                                    {
                                        "key": "site_id",
                                        "value": "2"
                                    }
                                ]
                            }
                        }
                    }
                ]
            }
        ]
    }


def save_postman_collection():
    """Generate and save the Postman collection to file."""
    collection = generate_postman_collection()
    
    filename = "Chantier_Service_API_Tests.postman_collection.json"
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(collection, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Postman collection saved as: {filename}")
    print("\n📋 To use this collection:")
    print("1. Import the JSON file into Postman")
    print("2. Set up your environment variables:")
    print("   - base_url: http://localhost:8000")
    print("   - Update tenant URLs as needed")
    print("3. Run 'Get Token' requests first to authenticate")
    print("4. Use the folder structure to test different scenarios")
    print("\n🏢 Tenant URLs:")
    print("   - Small:  http://small-company.beenaya.app:8000")
    print("   - Medium: http://medium-company.beenaya.app:8000") 
    print("   - Large:  http://large-company.beenaya.app:8000")


if __name__ == "__main__":
    save_postman_collection()