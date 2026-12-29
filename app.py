from pathlib import Path
import os

from flask import Flask, redirect, render_template, request, session, url_for

from src.prediction import CATEGORICAL_FIELDS, load_bundle, predict_price, year_bounds


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "dev-only-change-this-key")
MODEL_PATH = Path(__file__).resolve().parent / "models" / "lightgbm_model.joblib"


@app.route("/", methods=["GET", "POST"])
def index():
    try:
        bundle = load_bundle(MODEL_PATH)
    except FileNotFoundError:
        return render_template(
            "index.html",
            setup_error="Export your fitted model bundle to models/lightgbm_model.joblib, then refresh this page."
        ), 503
    except Exception:
        app.logger.exception("Could not load the saved model bundle.")
        return render_template(
            "index.html",
            setup_error="The model bundle could not be loaded. Re-export it using the same Python environment used for training."
        ), 503

    if request.method == "GET":
        state = session.pop("prediction_state", {})
        values = state.get("values", {})
        estimate = state.get("estimate")
        error = state.get("error")
    else:
        values = request.form.to_dict()
        estimate = None
        error = None

    if request.method == "POST":
        try:
            estimate = predict_price(values, bundle)
        except ValueError as exc:
            error = str(exc)
        except Exception:
            app.logger.exception("Prediction failed.")
            error = "Prediction failed. Check that the model and its dependencies match the training environment."

        session["prediction_state"] = {
            "values": values,
            "estimate": estimate,
            "error": error,
        }
        return redirect(url_for("index"))

    min_year, max_year = year_bounds(bundle)
    return render_template(
        "index.html",
        brands=sorted(bundle["models_by_brand"]),
        models_by_brand=bundle["models_by_brand"],
        options=bundle["options"],
        categorical_fields=CATEGORICAL_FIELDS,
        values=values,
        min_year=min_year,
        max_year=max_year,
        estimate=estimate,
        error=error,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
