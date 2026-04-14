# Flask SQLAlchemy Workout Application Backend

## Project Description

A RESTful API built with Flask and SQLAlchemy for managing workouts and exercises. Users can create and delete workouts and exercises, and associate exercises with workouts via a join table (`WorkoutExercises`) that tracks reps, sets, and duration.

---

## Installation

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd Flask-SQLAlchemy-Workout-Application-Backend
   ```

2. Install dependencies:
   ```bash
   pipenv install
   pipenv shell
   ```

3. Initialize and migrate the database:
   ```bash
   flask db init
   flask db migrate -m "initial migration"
   flask db upgrade head
   ```

4. Seed the database:
   ```bash
   python server/seed.py
   ```

---

## Run Instructions

```bash
flask run
```

The server runs on `http://localhost:5555` by default.

---

## Endpoints

### Workouts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workouts` | List all workouts with their associated exercises and workout_exercise details |
| GET | `/workouts/<id>` | Get a single workout by ID, including exercises and reps/sets/duration data |
| POST | `/workouts` | Create a new workout |
| DELETE | `/workouts/<id>` | Delete a workout and its associated WorkoutExercises |

**POST `/workouts` request body:**
```json
{
  "date": "2024-06-10",
  "duration_minutes": 45,
  "notes": "Upper body day"
}
```

---

### Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/exercises` | List all exercises with associated workouts |
| GET | `/exercises/<id>` | Get a single exercise by ID, including associated workouts |
| POST | `/exercises` | Create a new exercise |
| DELETE | `/exercises/<id>` | Delete an exercise and its associated WorkoutExercises |

**POST `/exercises` request body:**
```json
{
  "name": "Pull-up",
  "category": "strength",
  "equipment_needed": false
}
```

Valid `category` values: `strength`, `cardio`, `flexibility`, `balance`, `other`

---

### WorkoutExercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout with reps, sets, and duration |

**POST request body:**
```json
{
  "reps": 10,
  "sets": 3,
  "duration_seconds": 0
}
```

---

## Validations

### Table Constraints
- `exercises.name` — `NOT NULL`, `UNIQUE`
- `exercises.category` — `NOT NULL`
- `workouts.date` — `NOT NULL`
- `workouts.duration_minutes` — `CHECK >= 0`
- `workout_exercises.reps` — `CHECK >= 0`
- `workout_exercises.sets` — `CHECK >= 0`
- `workout_exercises.duration_seconds` — `CHECK >= 0`
- `workout_exercises (workout_id, exercise_id)` — `UNIQUE` (prevents duplicate exercise in same workout)

### Model Validations (`@validates`)
- `Exercise.name` — cannot be blank
- `Exercise.category` — must be one of the allowed values
- `Workout.duration_minutes` — must be >= 0
- `Workout.date` — cannot be None
- `WorkoutExercise.reps / sets / duration_seconds` — must be >= 0

### Schema Validations (marshmallow)
- `ExerciseSchema.name` — `Length(min=1)`
- `ExerciseSchema.category` — `OneOf([...])` allowed categories
- `WorkoutSchema.date` — required field
- `WorkoutSchema.duration_minutes` — `Range(min=0)`
- `WorkoutExerciseSchema.reps / sets / duration_seconds` — `Range(min=0)`
