#!/usr/bin/env python3

from datetime import date
from app import app
from models import db, Exercise, Workout, WorkoutExercise

with app.app_context():
    # Clear existing data in dependency order
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()
    db.session.commit()

    # Exercises
    squat = Exercise(name="Barbell Squat", category="strength", equipment_needed=True)
    run = Exercise(name="Treadmill Run", category="cardio", equipment_needed=True)
    plank = Exercise(name="Plank", category="strength", equipment_needed=False)
    yoga = Exercise(name="Downward Dog", category="flexibility", equipment_needed=False)
    bike = Exercise(name="Stationary Bike", category="cardio", equipment_needed=True)

    db.session.add_all([squat, run, plank, yoga, bike])
    db.session.commit()

    # Workouts
    w1 = Workout(date=date(2024, 6, 1), duration_minutes=60, notes="Leg day")
    w2 = Workout(date=date(2024, 6, 3), duration_minutes=45, notes="Cardio session")
    w3 = Workout(date=date(2024, 6, 5), duration_minutes=30, notes="Flexibility and core")

    db.session.add_all([w1, w2, w3])
    db.session.commit()

    # WorkoutExercises
    we1 = WorkoutExercise(workout_id=w1.id, exercise_id=squat.id, sets=4, reps=8, duration_seconds=0)
    we2 = WorkoutExercise(workout_id=w1.id, exercise_id=plank.id, sets=3, reps=1, duration_seconds=60)
    we3 = WorkoutExercise(workout_id=w2.id, exercise_id=run.id, sets=1, reps=0, duration_seconds=1800)
    we4 = WorkoutExercise(workout_id=w2.id, exercise_id=bike.id, sets=1, reps=0, duration_seconds=900)
    we5 = WorkoutExercise(workout_id=w3.id, exercise_id=yoga.id, sets=2, reps=5, duration_seconds=30)
    we6 = WorkoutExercise(workout_id=w3.id, exercise_id=plank.id, sets=3, reps=1, duration_seconds=45)

    db.session.add_all([we1, we2, we3, we4, we5, we6])
    db.session.commit()

    print("Seeded database successfully.")
    print(f"  Exercises: {Exercise.query.count()}")
    print(f"  Workouts:  {Workout.query.count()}")
    print(f"  WorkoutExercises: {WorkoutExercise.query.count()}")
