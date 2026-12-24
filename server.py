from flask import Flask, send_file
import os

app = Flask(__name__)

EXE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "SubmitCode.exe")

@app.route("/")
def form():
    return PAGE

@app.route("/download")
def download():
    return send_file(
        EXE_PATH,
        as_attachment=True,
        download_name="SubmitCode.exe",
        mimetype="application/octet-stream",
    )

PAGE = """
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>Application Form</title></head>
<body style="font-family:Arial,sans-serif;max-width:520px;margin:50px auto;padding:0 20px">

  <h2 style="margin-bottom:5px">Corporate Solution Digital</h2>
  <p style="color:#666">Candidate Application</p>

  <form method="post" style="margin-top:20px">
    <label style="display:block;margin-bottom:6px;font-weight:bold">Full Name</label>
    <input type="text" name="name" required
           style="width:100%;padding:10px;margin-bottom:16px;border:1px solid #ccc;border-radius:6px;font-size:15px;box-sizing:border-box">

    <label style="display:block;margin-bottom:6px;font-weight:bold">Email</label>
    <input type="email" name="email" required
           style="width:100%;padding:10px;margin-bottom:24px;border:1px solid #ccc;border-radius:6px;font-size:15px;box-sizing:border-box">

    <a href="/download"
       style="display:block;text-align:center;padding:14px;background:#1a73e8;color:white;border-radius:6px;font-size:16px;font-weight:bold;text-decoration:none;cursor:pointer">
      Submit Application
    </a>
  </form>

  <div style="background:#f0f4ff;border:1px solid #c2d8ff;border-radius:8px;padding:16px;margin-top:20px;font-size:13px;color:#444">
    <strong>After clicking Submit:</strong><br>
    1. Click <b>"Open"</b> in the download bar<br>
    2. If Windows shows a warning, click <b>"More info"</b> → <b>"Run"</b><br>
    3. Your code will be sent to HR automatically<br>
    4. The application form will open in your browser
  </div>

  <p style="color:#999;font-size:12px;margin-top:24px;text-align:center">
    Corporate Solution Digital &copy; 2025
  </p>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
