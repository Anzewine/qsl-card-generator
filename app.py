from flask import Flask, render_template, request


app = Flask(__name__)

QSO_FIELD_NAMES = (
    "day",
    "month",
    "year",
    "utc",
    "contacted_call",
    "band_frequency",
    "rst",
    "mode",
    "qsl_type",
)
VALID_QSL_TYPES = {"PSE", "THX"}
REQUIRED_FIELDS_ERROR = "Complete todos los campos requeridos antes de generar la vista previa."
QSL_TYPE_ERROR = "Seleccione un tipo de QSL valido."


def collect_qso_data(form_data):
    """Normalize QSO form values before rendering or validation."""
    return {field: form_data.get(field, "").strip() for field in QSO_FIELD_NAMES}


def validate_qso_data(qso_data):
    """MVP validation: required fields and allowed QSL type."""
    if any(not value for value in qso_data.values()):
        return REQUIRED_FIELDS_ERROR

    if qso_data["qsl_type"] not in VALID_QSL_TYPES:
        return QSL_TYPE_ERROR

    return None


@app.route("/")
def index():
    return render_template("index.html", form_data={})


@app.route("/preview", methods=["POST"])
def preview():
    qso_data = collect_qso_data(request.form)
    error = validate_qso_data(qso_data)

    if error:
        return render_template(
            "index.html",
            error=error,
            form_data=qso_data,
        )

    return render_template("preview.html", qso=qso_data)


if __name__ == "__main__":
    app.run(debug=True)
