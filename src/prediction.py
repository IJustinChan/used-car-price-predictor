"""Load the trusted fitted pipeline and validate inference inputs."""
from functools import lru_cache
from datetime import date
import math

import joblib
import numpy as np
import pandas as pd

CATEGORICAL_FIELDS = {
    "fuel_type": "Fuel type",
    "transmission_type": "Transmission",
    "ext_col": "Exterior colour",
    "int_col": "Interior colour",
    "accident": "Accident history",
    "clean_title": "Clean title status",
}


@lru_cache(maxsize=1)
def load_bundle(path):
    """Load once per application process. Only use a trusted joblib file."""
    bundle = joblib.load(path)
    if not isinstance(bundle, dict) or not {
        "pipeline", "options", "models_by_brand"
    }.issubset(bundle):
        raise ValueError("The model file must contain the pipeline and dropdown options.")
    if not bundle["models_by_brand"]:
        raise ValueError("No brand/model options were saved.")
    for field in CATEGORICAL_FIELDS:
        if not bundle["options"].get(field):
            raise ValueError(f"Missing dropdown options for {field}.")
    return bundle


def year_bounds(bundle):
    # Older bundles may not contain training year bounds.
    return (
        int(bundle.get("model_year_min", 1900)),
        int(bundle.get("model_year_max", date.today().year + 1)),
    )


def predict_price(form, bundle):
    """Return a real model prediction; raise ValueError for invalid inputs."""
    brand = form.get("brand", "")
    model = form.get("model", "")
    if brand not in bundle["models_by_brand"]:
        raise ValueError("Please select a valid brand.")
    if model not in bundle["models_by_brand"][brand]:
        raise ValueError("Please select a model for the chosen brand.")

    min_year, max_year = year_bounds(bundle)
    try:
        year = int(form.get("model_year", ""))
    except (TypeError, ValueError):
        raise ValueError("Enter a whole-number model year.") from None
    if not min_year <= year <= max_year:
        raise ValueError(f"Model year must be between {min_year} and {max_year}.")

    def number(field, label, optional=False):
        value = form.get(field, "").strip()
        if not value and optional:
            return np.nan
        try:
            result = float(value)
        except ValueError:
            raise ValueError(f"Enter a valid {label.lower()}.") from None
        if not math.isfinite(result) or result < 0:
            raise ValueError(f"{label} must be a finite, non-negative number.")
        return result

    mileage = number("mileage", "Mileage")
    row = {
        "brand": brand,
        "model": model,
        "model_year": year,
        "mileage": mileage,
        "horsepower": number("horsepower", "Horsepower", optional=True),
        "engine_size": number("engine_size", "Engine size", optional=True),
    }

    for field, label in CATEGORICAL_FIELDS.items():
        value = form.get(field, "")
        if value not in bundle["options"][field]:
            raise ValueError(f"Please select a valid {label.lower()}.")
        row[field] = value

    pipeline = bundle["pipeline"]
    # The notebook's fitted input schema may still include the dropped feature.
    # Supplying it is harmless when the ColumnTransformer ignores it.
    expected = getattr(pipeline, "feature_names_in_", None)
    if expected is not None:
        if "log_mileage" in expected:
            row["log_mileage"] = np.log1p(mileage)
        missing = set(expected) - row.keys()
        if missing:
            raise ValueError("The saved model requires a different input schema. Re-export the final pipeline.")
        vehicle = pd.DataFrame([row], columns=list(expected))
    else:
        vehicle = pd.DataFrame([row])

    # The saved pipeline performs imputation, scaling, encoding and prediction.
    estimate = float(pipeline.predict(vehicle)[0])
    if not math.isfinite(estimate) or estimate < 0:
        raise ValueError("The model could not produce a valid estimate for these details.")
    return estimate
