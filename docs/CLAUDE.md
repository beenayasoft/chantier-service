# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository contains comprehensive documentation AND implementation for the "chantier-service" module of the Beenaya platform - a construction site management system for SMBs in the construction industry. The project is designed as a Django-based microservice with multi-tenant architecture.

## Project Structure

The repository contains three main sections:

- **`architecture/`** - Technical architecture documentation
- **`backlog/`** - Feature specifications and user stories organized by epics
- **`chantier_service/`** - Django project implementation following the documented architecture

## Key Architecture Concepts

**Framework & Technology Stack:**
- Django 5.x with Django Rest Framework (DRF) for API exposition
- PostgreSQL database with multi-tenant schema-based isolation using `django-tenants`
- Microservice architecture with integration to multiple external services

**Multi-Tenant Architecture:**
- Each client company (tenant) has its own PostgreSQL schema
- Public schema contains shared models like Tenant
- Tenant routing via domain/subdomain (e.g., `entreprise-a.beenaya.app/chantiers`)

**Django Applications Structure:**
1. `core` - Cross-cutting concerns, base models, permissions
2. `sites` (or `chantiers`) - Main Site model and site management 
3. `planning` - Planning logic: phases, tasks, dependencies
4. `budget` - Financial tracking: budget lines, expenses, margin calculation
5. `resources` - Human and material resource allocation
6. `journal` - Site journal with entries, photos, and reporting

## External Service Integrations

The chantier-service integrates with:
- `tenant-service` - Tenant validation
- `authentification-service` - User details
- `tiers-service` - Clients and subcontractors
- `opportunite-service` - Quote details for site creation
- `gestion-materiel-service` - Material availability
- `gestion-stock-service` - Stock movement notifications
- `facturation-service` - Invoice generation
- `ged-service` - Document management

## Main Feature Areas (Epics)

1. **Site Creation & Overview** - Manual creation, creation from quotes, site listing, cockpit view
2. **Planning** - Phases, tasks, dependencies, Gantt visualization, schedule adjustments
3. **Budget Tracking** - Budget visualization, expense tracking, automatic cost allocation, margin analysis
4. **Resource Management** - Personnel and material allocation, subcontractor management
5. **Progress Tracking** - Mobile progress updates, site journal, photo documentation, reporting
6. **Progressive Billing** - Billable progress tracking, invoice proposal generation
7. **Document Management** - Document linking, activity timeline

## User Personas

- **Gérant** (Manager) - Business owner focused on profitability and overview
- **Conducteur de Travaux** (Project Manager) - Responsible for planning, budget tracking, coordination
- **Chef de Chantier** (Site Supervisor) - Daily operations, mobile data entry and consultation
- **Administratif** (Administrative) - Office tasks including billing and documentation

## Development Commands

**Django Project Setup:**
- Navigate to `chantier_service/` directory
- Install requirements: `pip install django django-tenants psycopg2-binary`
- Setup PostgreSQL database named "chantier"
- `python manage.py migrate_schemas --shared` - Create public schema tables
- `python manage.py migrate_schemas` - Create tenant schema tables
- `python manage.py createsuperuser` - Create admin user
- `python manage.py runserver` - Start development server

**Multi-Tenant Commands:**
- `python manage.py migrate_schemas --shared` - Migrate public schema only
- `python manage.py migrate_schemas --tenant` - Migrate all tenant schemas
- `python manage.py migrate_schemas` - Migrate both public and tenant schemas
- `python manage.py create_tenant` - Create a new tenant interactively

**Current Implementation Status:**
- Django 5.2.4 project with django-tenants multi-tenant architecture
- All documented Django apps are created: `core`, `sites`, `planning`, `budget`, `resources`, `journal`
- Complete models implementation following the documented architecture
- PostgreSQL database with tenant isolation via schemas
- Multi-tenant configuration with SHARED_APPS and TENANT_APPS separation

**Multi-Tenant Setup:**
- **SHARED_APPS** (public schema): `django_tenants`, `django.contrib.admin`, `django.contrib.auth`, `django.contrib.contenttypes`, `core`
- **TENANT_APPS** (tenant schemas): `sites`, `planning`, `budget`, `resources`, `journal`, `sessions`, `messages`, `staticfiles`
- **Tenant Model**: `core.Client` - represents each company/organization
- **Domain Model**: `core.Domain` - links domains to tenants for routing

**Development Context:**
This repository now contains both planning documentation AND the actual Django implementation. The code structure follows the architectural documentation, with the main Django project located in `chantier_service/`.