from marshmallow import Schema, fields, validate, validates, ValidationError, post_load
from datetime import date


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(dump_only=True)
    reps = fields.Int(load_default=0, validate=validate.Range(min=0, error="reps must be >= 0"))
    sets = fields.Int(load_default=0, validate=validate.Range(min=0, error="sets must be >= 0"))
    duration_seconds = fields.Int(load_default=0, validate=validate.Range(min=0, error="duration_seconds must be >= 0"))

    # Nested read-only representations
    exercise = fields.Nested(lambda: ExerciseSchema(only=("id", "name", "category", "equipment_needed")), dump_only=True)
    workout = fields.Nested(lambda: WorkoutSchema(only=("id", "date", "duration_minutes")), dump_only=True)

    @validates("reps")
    def validate_reps(self, value):
        if value is not None and value < 0:
            raise ValidationError("reps must be a non-negative integer.")

    @validates("sets")
    def validate_sets(self, value):
        if value is not None and value < 0:
            raise ValidationError("sets must be a non-negative integer.")


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, error="Name cannot be empty."))
    category = fields.Str(
        required=True,
        validate=validate.OneOf(
            ["strength", "cardio", "flexibility", "balance", "other"],
            error="Category must be one of: strength, cardio, flexibility, balance, other"
        )
    )
    equipment_needed = fields.Bool(load_default=False)
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema(exclude=("exercise",))), dump_only=True)
    workouts = fields.List(fields.Nested(lambda: WorkoutSchema(only=("id", "date", "duration_minutes", "notes"))), dump_only=True)


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True, format="%Y-%m-%d")
    duration_minutes = fields.Int(load_default=0, validate=validate.Range(min=0, error="duration_minutes must be >= 0"))
    notes = fields.Str(load_default=None)
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema(exclude=("workout",))), dump_only=True)
    exercises = fields.List(fields.Nested(ExerciseSchema(only=("id", "name", "category", "equipment_needed"))), dump_only=True)

    @validates("date")
    def validate_date(self, value):
        if value is None:
            raise ValidationError("date is required.")

    @validates("duration_minutes")
    def validate_duration(self, value):
        if value is not None and value < 0:
            raise ValidationError("duration_minutes must be a non-negative integer.")


# Singleton schema instances
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)
