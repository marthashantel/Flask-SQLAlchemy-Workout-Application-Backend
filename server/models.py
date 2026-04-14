from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates

db = SQLAlchemy()


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)

    workout_exercises = db.relationship("WorkoutExercise", back_populates="exercise", cascade="all, delete-orphan")
    workouts = db.relationship("Workout", secondary="workout_exercises", back_populates="exercises", viewonly=True)

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise name cannot be empty.")
        return value

    @validates("category")
    def validate_category(self, key, value):
        allowed = ["strength", "cardio", "flexibility", "balance", "other"]
        if value not in allowed:
            raise ValueError(f"Category must be one of: {', '.join(allowed)}")
        return value

    def __repr__(self):
        return f"<Exercise id={self.id} name={self.name}>"


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False, default=0)
    notes = db.Column(db.Text)

    __table_args__ = (
        db.CheckConstraint("duration_minutes >= 0", name="check_duration_non_negative"),
    )

    workout_exercises = db.relationship("WorkoutExercise", back_populates="workout", cascade="all, delete-orphan")
    exercises = db.relationship("Exercise", secondary="workout_exercises", back_populates="workouts", viewonly=True)

    @validates("duration_minutes")
    def validate_duration(self, key, value):
        if value is None or value < 0:
            raise ValueError("duration_minutes must be a non-negative integer.")
        return value

    @validates("date")
    def validate_date(self, key, value):
        if value is None:
            raise ValueError("Workout date is required.")
        return value

    def __repr__(self):
        return f"<Workout id={self.id} date={self.date}>"


class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"


    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)
    reps = db.Column(db.Integer, default=0)
    sets = db.Column(db.Integer, default=0)
    duration_seconds = db.Column(db.Integer, default=0)

    __table_args__ = (
        db.CheckConstraint("reps >= 0", name="check_reps_non_negative"),
        db.CheckConstraint("sets >= 0", name="check_sets_non_negative"),
        db.CheckConstraint("duration_seconds >= 0", name="check_duration_seconds_non_negative"),
        db.UniqueConstraint("workout_id", "exercise_id", name="uq_workout_exercise"),
    )

    workout = db.relationship("Workout", back_populates="workout_exercises")
    exercise = db.relationship("Exercise", back_populates="workout_exercises")

    @validates("reps", "sets", "duration_seconds")
    def validate_non_negative(self, key, value):
        if value is not None and value < 0:
            raise ValueError(f"{key} must be a non-negative integer.")
        return value

    def __repr__(self):
        return f"<WorkoutExercise workout_id={self.workout_id} exercise_id={self.exercise_id}>"
