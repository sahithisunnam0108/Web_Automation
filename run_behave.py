# import os
# import subprocess
# import sys
# from dotenv import load_dotenv

# load_dotenv()

# test_tag = os.getenv("TEST_SUITE", "")

# feature_folder = "tests"

# # ✅ Use current Python interpreter (IMPORTANT FIX)
# command = [
#     sys.executable,
#     "-m",
#     "behave",
#     feature_folder,
#     "--format=pretty",
#     "--no-skipped",
#     "--no-capture"
# ]

# if test_tag:
#     command.append(f"--tags={test_tag}")

# print(f"Running command: {' '.join(command)}")

# result = subprocess.run(command)

# if result.returncode != 0:
#     print("❌ Tests failed")
# else:
#     print("✅ Tests passed")


# command = [
#     sys.executable,
#     "-m",
#     "behave",
#     feature_folder,
#     "--format=pretty",
#     "--no-skipped",
#     "--no-capture",
#     "-v"   # <-- add this
# ]

# to print all steps in logs irrespective of print statements in step defination file

# import os
# import subprocess
# import sys
# from dotenv import load_dotenv

# load_dotenv()

# test_tag = os.getenv("TEST_SUITE", "")
# feature_folder = "tests"

# reports_dir = "reports"
# os.makedirs(reports_dir, exist_ok=True)

# json_report = os.path.join(reports_dir, "behave_report.json")
# html_report = os.path.join(reports_dir, "cucumber_report.html")

# # Step 1: Run Behave tests
# behave_cmd = [
#     sys.executable,
#     "-m", "behave",
#     feature_folder,
#     "--format=json.pretty",
#     f"--outfile={json_report}",
#     "--no-skipped",
#     "--quiet"
# ]

# if test_tag:
#     behave_cmd.append(f"--tags={test_tag}")

# print(f"Running Behave tests:\n{' '.join(behave_cmd)}\n")
# result = subprocess.run(behave_cmd)

# # Step 2: Generate HTML report (Windows-safe)
# behave_html_path = os.path.join(os.path.dirname(sys.executable), "behave-html-formatter.exe")

# if os.path.exists(json_report) and os.path.exists(behave_html_path):
#     try:
#         subprocess.run([
#             behave_html_path,
#             "--input", json_report,
#             "--output", html_report
#         ], check=True)
#         print(f"\n🎉 HTML report generated: {html_report}")
#     except subprocess.CalledProcessError:
#         print("\n❌ Failed to generate HTML report using behave-html-formatter.exe")
# else:
#     print("\n❌ Could not generate HTML report. Ensure 'behave-html-formatter' is installed in the venv.")
#     print(f"Expected executable: {behave_html_path}")

# # Step 3: Print summary
# if result.returncode == 0:
#     print("\n✅ All tests passed")
# else:
#     print("\n❌ Some tests failed. Check reports for details")
#     sys.exit(result.returncode)


# import os
# import subprocess
# import sys
# from dotenv import load_dotenv
# from generate_report import generate_html_report

# # Load environment variables
# load_dotenv()

# test_tag = os.getenv("TEST_SUITE", "")
# feature_folder = "tests"

# # Create reports folder if not exists
# reports_dir = "reports"
# os.makedirs(reports_dir, exist_ok=True)

# # Report paths
# json_report = os.path.join(reports_dir, "behave_report.json")
# html_report = os.path.join(reports_dir, "behave_report.html")

# # -------------------------------
# # Step 1: Run Behave Tests
# # -------------------------------
# # behave_cmd = [
# #     sys.executable,
# #     "-m",
# #     "behave",
# #     feature_folder,
# #     "--format=pretty",          # show steps (Given/When/Then)
# #     "--format=json.pretty",     # generate JSON report
# #     f"--outfile={json_report}", # save JSON
# #     "--no-skipped",
# #     "--no-capture"              # show print logs
# # ]
# behave_cmd = [
#     sys.executable,
#     "-m",
#     "behave",
#     feature_folder,
#     "--format=json",                # ✅ FIRST
#     f"--outfile={json_report}",     # ✅ attach to JSON
#     "--format=pretty",              # ✅ console output
#     "--no-skipped",
#     "--no-capture"
# ]
# # Add tag if provided
# if test_tag:
#     behave_cmd.append(f"--tags={test_tag}")

# print(f"\n🚀 Running Behave tests:\n{' '.join(behave_cmd)}\n")

# result = subprocess.run(behave_cmd)

# # -------------------------------
# # Step 2: Generate HTML Report
# # -------------------------------
# if os.path.exists(json_report):
#     print("\n📊 Generating HTML report...")
#     generate_html_report(json_report, html_report)
# else:
#     print("\n❌ JSON report not found. Skipping HTML generation.")

# # -------------------------------
# # Step 3: Open Report Automatically (optional)
# # -------------------------------
# if os.path.exists(html_report):
#     try:
#         os.startfile(html_report)  # Windows only
#     except:
#         pass

# # -------------------------------
# # Step 4: Final Status
# # -------------------------------
# if result.returncode == 0:
#     print("\n✅ All tests passed")
# else:
#     print("\n❌ Some tests failed. Check HTML report for details")
#     sys.exit(result.returncode)

import os
import subprocess
import sys
import webbrowser
from dotenv import load_dotenv
from generate_report import generate_html_report

load_dotenv()

test_tag = os.getenv("TEST_SUITE", "")
feature_folder = "tests"

reports_dir = "reports"
os.makedirs(reports_dir, exist_ok=True)

json_report = os.path.join(reports_dir, "behave_report.json")
html_report = os.path.join(reports_dir, "behave_report.html")

# साफ old report
if os.path.exists(json_report):
    os.remove(json_report)

# -------------------------------
# Step 1: Run Behave Tests
# -------------------------------
behave_cmd = [
    sys.executable,
    "-m",
    "behave",
    feature_folder,
    "--format", "json",
    "--outfile", json_report,
    "--format", "pretty",
    "--no-skipped",
    "--no-capture"
]

if test_tag:
    behave_cmd.extend(["--tags", test_tag])

print(f"\n🚀 Running Behave tests:\n{' '.join(behave_cmd)}\n")

result = subprocess.run(behave_cmd)

# -------------------------------
# Step 2: Generate HTML Report
# -------------------------------
if os.path.exists(json_report) and os.path.getsize(json_report) > 0:
    print("\n📊 Generating HTML report...")
    generate_html_report(json_report, html_report)
else:
    print("\n❌ JSON report not found or empty. Skipping HTML generation.")

# -------------------------------
# Step 3: Open Report
# -------------------------------
if os.path.exists(html_report):
    webbrowser.open(f"file://{os.path.abspath(html_report)}")

# -------------------------------
# Step 4: Final Status
# -------------------------------
if result.returncode == 0:
    print("\n✅ All tests passed")
else:
    print("\n❌ Some tests failed. Check HTML report for details")
    sys.exit(result.returncode)