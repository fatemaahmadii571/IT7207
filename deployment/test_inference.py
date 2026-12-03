
import json
import unittest

from inference import input_fn


VALID_INPUT = {
    "Type": "M",
    "Air temperature [K]": 300.1,
    "Process temperature [K]": 310.2,
    "Rotational speed [rpm]": 1500,
    "Torque [Nm]": 40.0,
    "Tool wear [min]": 120
}


class TestInferenceInputValidation(unittest.TestCase):

    def test_valid_input(self):
        result = input_fn(
            json.dumps(VALID_INPUT),
            "application/json"
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(list(result.columns), [
            "Type",
            "Air temperature [K]",
            "Process temperature [K]",
            "Rotational speed [rpm]",
            "Torque [Nm]",
            "Tool wear [min]"
        ])

    def test_missing_field(self):
        data = VALID_INPUT.copy()
        del data["Torque [Nm]"]

        with self.assertRaisesRegex(
            ValueError, "Missing required fields"
        ):
            input_fn(json.dumps(data), "application/json")

    def test_unsupported_type(self):
        data = VALID_INPUT.copy()
        data["Type"] = "X"

        with self.assertRaisesRegex(ValueError, "Type must be"):
            input_fn(json.dumps(data), "application/json")

    def test_nonnumeric_value(self):
        data = VALID_INPUT.copy()
        data["Torque [Nm]"] = "invalid"

        with self.assertRaisesRegex(ValueError, "must be numeric"):
            input_fn(json.dumps(data), "application/json")

    def test_nonfinite_value(self):
        data = VALID_INPUT.copy()
        data["Torque [Nm]"] = "NaN"

        with self.assertRaisesRegex(ValueError, "must be finite"):
            input_fn(json.dumps(data), "application/json")


if __name__ == "__main__":
    unittest.main()
