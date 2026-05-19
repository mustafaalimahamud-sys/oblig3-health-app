"""
Health module containing the Health class for BMI calculation
and health advice.
"""

class Health:
    """Represents a health record for a person."""

    def __init__(self, name: str, weight_kg: float, height_m: float):
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string")

        if weight_kg <= 0:
            raise ValueError("Weight must be greater than 0")

        if height_m <= 0:
            raise ValueError("Height must be greater than 0")

        self.name = name
        self.weight_kg = weight_kg
        self.height_m = height_m
        self.bmi = round(weight_kg / (height_m ** 2), 2)

    def get_category(self) -> str:
        """Return BMI category."""
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 25:
            return "Normal"
        elif self.bmi < 30:
            return "Overweight"
        return "Obese"

    def get_health_advice(self) -> str:
        """Return health advice based on BMI category."""
        category = self.get_category()

        if category == "Underweight":
            return (
                "Your BMI indicates that you are underweight. "
                "Consider increasing your calorie intake with nutritious foods "
                "and consult a health professional if needed."
            )

        if category == "Normal":
            return (
                "Your BMI is within the normal range. "
                "Maintain a balanced diet and regular exercise to keep "
                "your body healthy."
            )

        if category == "Overweight":
            return (
                "Your BMI indicates that you are overweight. "
                "Consider increasing physical activity and improving your diet "
                "to maintain a healthier weight."
            )

        return (
            "Your BMI indicates obesity. "
            "It may be beneficial to consult a healthcare professional "
            "and adopt healthier lifestyle habits."
        )

    def get_ideal_weight(self) -> float:
        """Calculate ideal weight using formula 22 × height²."""
        return round(22 * (self.height_m ** 2), 1)
