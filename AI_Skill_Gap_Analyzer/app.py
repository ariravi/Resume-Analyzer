from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from pathlib import Path
from config import Config
from database.db_manager import init_db, save_analysis, get_recent_analyses
from services.analysis_service import analyze_resume

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)
    init_db(app.config["DATABASE_PATH"])

    @app.route("/", methods=["GET"])
    def index():
        return render_template("index.html")

    @app.route("/analyze", methods=["POST"])
    def analyze():
        uploaded = request.files.get("resume")
        if not uploaded or not uploaded.filename:
            flash("Please choose a PDF resume.", "error")
            return redirect(url_for("index"))
        if not uploaded.filename.lower().endswith(".pdf"):
            flash("Only PDF files are supported.", "error")
            return redirect(url_for("index"))

        filename = secure_filename(uploaded.filename)
        if not filename:
            flash("Invalid filename.", "error")
            return redirect(url_for("index"))

        saved_path = Path(app.config["UPLOAD_FOLDER"]) / filename
        # Avoid overwriting an earlier upload with the same name.
        if saved_path.exists():
            saved_path = saved_path.with_name(f"{saved_path.stem}_{os_random_token()}{saved_path.suffix}")
        uploaded.save(saved_path)

        try:
            result = analyze_resume(str(saved_path), app.config["JOB_ROLES_PATH"])
            analysis_id = save_analysis(
                app.config["DATABASE_PATH"],
                filename,
                result["extracted_skills"],
                result["top_roles"],
                result["skill_gaps"]
            )
            result["analysis_id"] = analysis_id
            result["filename"] = saved_path.name
            return render_template("results.html", result=result)
        except Exception as exc:
            app.logger.exception("Resume analysis failed")
            flash(f"Could not analyze this PDF: {exc}", "error")
            return redirect(url_for("index"))
        finally:
            # Keep uploaded resumes available for local debugging/history is stored in DB.
            pass

    @app.route("/history")
    def history():
        records = get_recent_analyses(app.config["DATABASE_PATH"])
        return render_template("history.html", records=records)

    @app.route("/health")
    def health():
        return {"status": "ok"}

    return app

def os_random_token():
    import secrets
    return secrets.token_hex(3)

app = create_app()

# if __name__ == "__main__":
#     app.run(debug=True)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=True)



