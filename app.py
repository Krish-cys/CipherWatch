from flask import Flask
from flask import render_template
from flask import request
import os

from scanners.website_scanner import get_certificate
from scanners.certificate_scanner import analyze_certificate

from scanners.zip_scanner import extract_zip
from scanners.code_scanner import scan_directory

from analyzer.risk_engine import assess_risk
from analyzer.pqc_advisor import get_recommendation
from analyzer.scoring_engine import calculate_score

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():

    hostname = request.form["hostname"]

    try:

        cert_info = get_certificate(hostname)

        crypto_info = analyze_certificate(hostname)

        risk = assess_risk(
            crypto_info["algorithm"]
        )

        recommendation = get_recommendation(
            crypto_info["algorithm"]
        )

        result = {

            "hostname": hostname,
            "tls_version": cert_info["tls_version"],
            "algorithm": crypto_info["algorithm"],
            "key_size": crypto_info["key_size"],
            "risk": risk,
            "recommendation": recommendation
        }

        return render_template(
            "result.html",
            result=result
        )

    except Exception as e:

        return render_template(
            "result.html",
            error=str(e)
        )


@app.route("/upload")
def upload_page():

    return render_template(
        "upload.html"
    )


@app.route("/scan_code", methods=["POST"])
def scan_code():

    try:

        uploaded_file = request.files["zipfile"]

        save_path = os.path.join(
            UPLOAD_FOLDER,
            uploaded_file.filename
        )

        uploaded_file.save(save_path)

        print("\n===================")
        print("ZIP Uploaded")
        print(save_path)

        extracted_folder = extract_zip(
            save_path
        )

        print("Extracted To:")
        print(extracted_folder)

        findings = scan_directory(
            extracted_folder
        )

        print("\nFindings:")

        for item in findings:
            print(item)

        score = calculate_score(
            findings
        )

        print("Score:", score)

        print("===================\n")

        return render_template(
            "upload.html",
            findings=findings,
            score=score,
            total=len(findings)
        )

    except Exception as e:

        print("ERROR:", e)

        return render_template(
            "upload.html",
            error=str(e)
        )


if __name__ == "__main__":

    app.run(
        debug=True,
        use_reloader=False
    )
