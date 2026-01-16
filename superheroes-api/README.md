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
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up the database:
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

4. Seed the database:
```bash
python seed.py
```

5. Run the application:
```bash
python run.py
```

The API will be available at `http://localhost:5555`.

## API Endpoints

- `GET /heroes` - Get all heroes
- `GET /heroes/:id` - Get a specific hero with their powers
- `GET /powers` - Get all powers
- `GET /powers/:id` - Get a specific power
- `PATCH /powers/:id` - Update a power's description
- `POST /hero_powers` - Create a new hero-power association

## Testing

Import the provided Postman collection to test the endpoints.