"Predict one delivery, from the command line."

import pandas as pd
from pathlib import Path

from delivery import load_model


def main():
    # Find the directory where predict.py is located.
    # predict.py is inside the work/ directory.
    work_dir = Path(__file__).resolve().parent

    # Load the saved model from work/model.joblib
    model_path = work_dir / "model.joblib"
    model = load_model(model_path)

    # Create a one-row DataFrame containing the order details.
    order = pd.DataFrame([{
        "distance_km": 7,
        "prep_time_min": 25,
        "traffic_level": 3,
        "rain": 0
    }])

    # Use the trained model to predict delivery time.
    prediction = model.predict(order)

    # Get the predicted delivery time.
    minutes = prediction[0]

    # Print the prediction with one decimal place.
    print(f"PREDICTION: {minutes:.1f}")

    # Return 0 to indicate successful execution.
    return 0


# Run main() only when this file is executed directly.
if __name__ == "__main__":
    raise SystemExit(main())
