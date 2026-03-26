# import json

# def generate_html_report(json_path, html_path):
#     try:
#         with open(json_path, encoding="utf-8") as f:
#             data = json.load(f)
#     except json.JSONDecodeError:
#         print("❌ JSON file is invalid or empty")
#         return

#     html = "<html><body><h1>Behave Report</h1>"

#     for feature in data:
#         html += f"<h2>Feature: {feature.get('name')}</h2>"

#         for scenario in feature.get("elements", []):
#             status = scenario.get("status", "unknown")
#             html += f"<h3>{scenario.get('name')} - {status}</h3>"

#             for step in scenario.get("steps", []):
#                 step_status = step.get("result", {}).get("status", "unknown")
#                 html += f"<p>{step.get('keyword')} {step.get('name')} - {step_status}</p>"

#     html += "</body></html>"

#     with open(html_path, "w", encoding="utf-8") as f:
#         f.write(html)

#     print(f"✅ HTML report generated: {html_path}")

import json
from datetime import datetime

def generate_html_report(json_path, html_path):
    try:
        with open(json_path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("❌ JSON file not found")
        return
    except json.JSONDecodeError:
        print("❌ JSON file is invalid or empty")
        return

    # Summary counters
    total_scenarios = 0
    passed = 0
    failed = 0

    html = f"""
    <html>
    <head>
        <title>Behave Test Report</title>
        <style>
            body {{ font-family: Arial; padding: 20px; }}
            h1 {{ color: #2c3e50; }}
            .passed {{ color: green; }}
            .failed {{ color: red; }}
            .skipped {{ color: orange; }}
            .scenario {{ margin-left: 20px; }}
            .step {{ margin-left: 40px; }}
            .box {{ border:1px solid #ddd; padding:10px; margin-bottom:15px; border-radius:8px; }}
        </style>
    </head>
    <body>
        <h1>🧪 Behave Automation Report</h1>
        <p><b>Execution Time:</b> {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
    """

    for feature in data:
        html += f"<div class='box'><h2>📌 Feature: {feature.get('name')}</h2>"

        for scenario in feature.get("elements", []):
            total_scenarios += 1
            status = scenario.get("status", "unknown")

            if status == "passed":
                passed += 1
            elif status == "failed":
                failed += 1

            html += f"<div class='scenario'><h3 class='{status}'>▶ Scenario: {scenario.get('name')} - {status.upper()}</h3>"

            for step in scenario.get("steps", []):
                step_status = step.get("result", {}).get("status", "unknown")
                html += f"<p class='step {step_status}'>✔ {step.get('keyword')} {step.get('name')} - {step_status}</p>"

            html += "</div>"

        html += "</div>"

    # Summary section
    html += f"""
        <hr>
        <h2>📊 Summary</h2>
        <p>Total Scenarios: {total_scenarios}</p>
        <p class='passed'>Passed: {passed}</p>
        <p class='failed'>Failed: {failed}</p>
    """

    html += "</body></html>"

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✅ HTML report generated: {html_path}")


#     def get_status_class(status):
#     return {
#         "passed": "status-passed",
#         "failed": "status-failed",
#         "skipped": "status-skipped"
#     }.get(status, "status-unknown")


# def generate_html_report(json_path, html_path):
#     import json
#     from datetime import datetime

#     with open(json_path, encoding="utf-8") as f:
#         data = json.load(f)

#     html = f"""
#     <!DOCTYPE html>
#     <html>
#     <head>
#         <title>Behave Report</title>
#         <style>
#             body {{
#                 font-family: Arial;
#                 background: #f5f7fa;
#                 margin: 0;
#             }}
#             .container {{
#                 width: 90%;
#                 margin: auto;
#                 padding: 20px;
#             }}
#             h1 {{
#                 text-align: center;
#             }}
#             .feature {{
#                 background: white;
#                 padding: 15px;
#                 border-radius: 10px;
#                 margin-bottom: 20px;
#                 box-shadow: 0 2px 8px rgba(0,0,0,0.1);
#             }}
#             .scenario {{
#                 margin-top: 10px;
#                 padding: 10px;
#                 border-left: 5px solid #ccc;
#             }}
#             .step {{
#                 margin-left: 20px;
#                 padding: 5px;
#             }}
#             .status-passed {{ color: green; }}
#             .status-failed {{ color: red; }}
#             .status-skipped {{ color: orange; }}
#             .status-unknown {{ color: gray; }}
#         </style>
#     </head>

#     <body>
#         <div class="container">
#             <h1>🧪 Behave Test Report</h1>
#             <p><b>Execution Time:</b> {datetime.now()}</p>
#     """

#     for feature in data:
#         html += f"<div class='feature'>"
#         html += f"<h2>📌 {feature['name']}</h2>"

#         for scenario in feature.get("elements", []):
#             status = scenario.get("status", "unknown")
#             status_class = get_status_class(status)

#             html += f"<div class='scenario'>"
#             html += f"<h3 class='{status_class}'>▶ {scenario['name']} ({status.upper()})</h3>"

#             for step in scenario.get("steps", []):
#                 step_status = step.get("result", {}).get("status", "unknown")
#                 step_class = get_status_class(step_status)

#                 html += f"""
#                 <div class='step {step_class}'>
#                     ✔ {step.get('keyword')} {step.get('name')} → {step_status}
#                 </div>
#                 """

#             html += "</div>"

#         html += "</div>"

#     html += "</div></body></html>"

#     with open(html_path, "w", encoding="utf-8") as f:
#         f.write(html)

#     print(f"✅ Report generated: {html_path}")