# Superheroes API

A Flask RESTful API for tracking heroes and their superpowers.

## Features

- RESTful API with proper HTTP methods and status codes
- CRUD operations for Heroes and Powers
- Many-to-many relationship between Heroes and Powers through HeroPowers
- Input validation
- Proper error handling
- JSON responses

## Models

### Hero
- `id`: Integer, primary key
- `name`: String, required
- `super_name`: String, required

### Power
- `id`: Integer, primary key
- `name`: String, required
- `description`: String, required (minimum 20 characters)

### HeroPower
- `id`: Integer, primary key
- `strength`: String, must be one of: 'Strong', 'Weak', 'Average'
- `hero_id`: Integer, foreign key to Hero
- `power_id`: Integer, foreign key to Power

## Relationships
- A Hero has many Powers through HeroPower
- A Power has many Heroes through HeroPower
- A HeroPower belongs to a Hero and belongs to a Power

## Setup Instructions

1. Clone the repository:
```bash
git clone <your-repository-url>
cd superheroes-api