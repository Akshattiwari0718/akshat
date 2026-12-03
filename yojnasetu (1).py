"""
YojanaSetu - Right Scheme. Right Entrepreneur.
Built using Standard Python (zero external dependencies required).
Run with: python yojanasetu.py
Then open: http://localhost:8000
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
import webbrowser


# ==========================================
# 1. CORE PYTHON LOGIC: SCHEME RECOMMENDER
# ==========================================
def recommend_scheme(purpose, family_income_lakh, project_cost_lakh):
    """
    Rule engine that checks NSFDC eligibility (family income <= 5 Lakh)
    and recommends Micro Finance, Term Loan, or Education Loan.
    """
    if family_income_lakh > 5.0:
        return {
            "eligible": False,
            "scheme_name": "Not Eligible (Income Exceeds Ceiling)",
            "message": "NSFDC concessional loan schemes require an annual family income of Rs. 5.00 Lakh or less.",
            "max_limit": "N/A",
            "interest_rate": 0.0,
            "moratorium": "N/A",
            "cover_percent": 0,
        }

    if purpose == "education":
        if project_cost_lakh > 30.0:
            return {
                "eligible": False,
                "scheme_name": "Cost Exceeds Education Loan Cap",
                "message": "NSFDC Education Loan covers projects up to Rs. 30.00 Lakh.",
                "max_limit": "Rs. 30.00 Lakh",
                "interest_rate": 6.5,
                "moratorium": "12 Months",
                "cover_percent": 90,
            }
        return {
            "eligible": True,
            "scheme_name": "NSFDC Education Loan Scheme",
            "message": "Ideal for higher professional and technical education in India or abroad.",
            "max_limit": "Up to Rs. 30.00 Lakh",
            "interest_rate": 6.5,
            "moratorium": "12 Months (Course duration + grace period)",
            "cover_percent": 90,
        }

    # Business / Entrepreneurship Schemes
    if project_cost_lakh <= 1.40:
        return {
            "eligible": True,
            "scheme_name": "NSFDC Micro Finance Scheme",
            "message": "Best suited for small self-employment ventures, retail shops, and micro-units.",
            "max_limit": "Up to Rs. 1.40 Lakh",
            "interest_rate": 6.5,
            "moratorium": "3 Months",
            "cover_percent": 90,
        }
    elif project_cost_lakh <= 50.0:
        return {
            "eligible": True,
            "scheme_name": "NSFDC Term Loan Scheme",
            "message": "Designed for medium-to-large commercial projects, manufacturing, and service units.",
            "max_limit": "Up to Rs. 50.00 Lakh",
            "interest_rate": 8.0,
            "moratorium": "6 Months",
            "cover_percent": 90,
        }
    else:
        return {
            "eligible": False,
            "scheme_name": "Cost Exceeds NSFDC Term Loan Limit",
            "message": "NSFDC Term Loan supports project costs up to Rs. 50.00 Lakh.",
            "max_limit": "Rs. 50.00 Lakh",
            "interest_rate": 8.0,
            "moratorium": "6 Months",
            "cover_percent": 90,
        }


# ==========================================
# 2. CORE PYTHON LOGIC: EMI CALCULATOR
# ==========================================
def calculate_emi(project_cost_inr, annual_interest_rate, tenure_years):
    """
    Calculates 90% NSFDC project cover, monthly EMI, total interest,
    and total repayment using standard amortisation formula.
    """
    loan_principal = project_cost_inr * 0.90  # 90% NSFDC project cover
    monthly_rate = (annual_interest_rate / 12.0) / 100.0
    months = int(tenure_years * 12)

    if monthly_rate == 0 or months == 0:
        emi = loan_principal / max(months, 1)
    else:
        emi = (
            loan_principal
            * monthly_rate
            * ((1 + monthly_rate) ** months)
            / (((1 + monthly_rate) ** months) - 1)
        )

    total_payment = emi * months
    total_interest = total_payment - loan_principal

    return {
        "project_cost": round(project_cost_inr),
        "loan_principal": round(loan_principal),
        "monthly_emi": round(emi),
        "total_interest": round(total_interest),
        "total_payment": round(total_payment),
        "months": months,
    }


# ==========================================
# 3. HTML TEMPLATE RENDERER (SLIDE 1 THEME)
# ==========================================
def render_page(purpose="business", income="2.5", cost_lakh="1.0",
                emi_cost="100000", emi_rate="6.5", emi_years="3"):
    # Run Python Scheme Recommender
    try:
        inc_val = float(income)
        cost_val = float(cost_lakh)
    except ValueError:
        inc_val, cost_val = 2.5, 1.0

    rec = recommend_scheme(purpose, inc_val, cost_val)

    # Run Python EMI Calculator
    try:
        c_inr = float(emi_cost)
        r_val = float(emi_rate)
        y_val = float(emi_years)
    except ValueError:
        c_inr, r_val, y_val = 100000.0, 6.5, 3.0

    emi_res = calculate_emi(c_inr, r_val, y_val)

    badge_color = "#1c8c94" if rec["eligible"] else "#b91c1c"
    bg_box = "#eaf4f4" if rec["eligible"] else "#fef2f2"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>YojanaSetu - Python Web App</title>
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: Arial, sans-serif; }}
        body {{ background: #ffffff; color: #1e3a4c; padding: 36px 20px; max-width: 920px; margin: 0 auto; }}
        .header {{ margin-bottom: 24px; }}
        .title {{ font-size: 36px; font-weight: 700; color: #1e3a4c; }}
        .subtitle {{ font-size: 16px; color: #3a5a6e; margin-top: 4px; font-weight: 600; }}
        .headline {{ font-size: 26px; font-weight: 700; margin: 22px 0 8px; color: #1e3a4c; }}
        .desc {{ font-size: 15px; color: #4f6a7a; line-height: 1.5; max-width: 560px; }}
        
        /* Slide 1 3-Step Box */
        .steps-box {{
            background: #eaf4f4;
            border-radius: 18px;
            padding: 36px 24px;
            display: flex;
            justify-content: space-around;
            text-align: center;
            margin: 28px 0;
            flex-wrap: wrap;
            gap: 20px;
        }}
        .step {{ flex: 1; min-width: 180px; }}
        .circle {{
            width: 68px; height: 68px;
            background: #1c8c94;
            color: #ffffff;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            font-weight: 700;
            margin: 0 auto 14px;
        }}
        .step-label {{ font-size: 16px; font-weight: 700; color: #1e3a4c; }}

        /* Tool Cards */
        .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 24px; }}
        @media (max-width: 720px) {{ .grid {{ grid-template-columns: 1fr; }} }}
        .card {{
            border: 2px solid #eaf4f4;
            border-radius: 16px;
            padding: 24px;
            background: #ffffff;
        }}
        .card h3 {{ font-size: 20px; margin-bottom: 16px; color: #1e3a4c; }}
        label {{ display: block; font-size: 13px; font-weight: 700; margin: 12px 0 5px; color: #3a5a6e; }}
        input, select {{
            width: 100%; padding: 10px 12px;
            border: 1px solid #bfd8d8; border-radius: 8px;
            font-size: 14px; color: #1e3a4c;
        }}
        button {{
            margin-top: 16px; width: 100%;
            background: #1c8c94; color: #ffffff;
            border: none; padding: 12px;
            border-radius: 8px; font-size: 15px;
            font-weight: 700; cursor: pointer;
        }}
        button:hover {{ background: #156d73; }}
        .result-box {{
            margin-top: 18px; padding: 16px;
            background: {bg_box}; border-radius: 12px;
            border-left: 5px solid {badge_color};
        }}
        .emi-box {{
            margin-top: 18px; padding: 16px;
            background: #eaf4f4; border-radius: 12px;
            border-left: 5px solid #1c8c94;
        }}
        .result-title {{ font-size: 17px; font-weight: 700; color: {badge_color}; margin-bottom: 6px; }}
        .meta {{ font-size: 13px; color: #2b4c5e; margin-top: 4px; line-height: 1.5; }}
        .footer {{ text-align: center; font-size: 15px; color: #3a5a6e; margin-top: 32px; font-weight: 600; }}
    </style>
</head>
<body>

    <div class="header">
        <div class="title">YojanaSetu</div>
        <div class="subtitle">Right Scheme. Right Entrepreneur.</div>
        <div class="headline">Find the right support for your next step</div>
        <div class="desc">A simple, accessible concept for discovering suitable government schemes and understanding eligibility.</div>
    </div>

    <div class="steps-box">
        <div class="step">
            <div class="circle">01</div>
            <div class="step-label">Share your needs</div>
        </div>
        <div class="step">
            <div class="circle">02</div>
            <div class="step-label">Explore suitable schemes</div>
        </div>
        <div class="step">
            <div class="circle">03</div>
            <div class="step-label">Understand next steps</div>
        </div>
    </div>

    <form method="GET" action="/">
        <div class="grid">
            <!-- 1. WHICH SCHEME IS RIGHT -->
            <div class="card">
                <h3>1. Which Scheme is Right?</h3>
                <label>Need / Purpose</label>
                <select name="purpose">
                    <option value="business" {"selected" if purpose == "business" else ""}>Business / Self-Employment</option>
                    <option value="education" {"selected" if purpose == "education" else ""}>Higher Education</option>
                </select>

                <label>Annual Family Income (in Rs. Lakh)</label>
                <input type="number" step="0.1" name="income" value="{income}" required>

                <label>Estimated Project / Course Cost (in Rs. Lakh)</label>
                <input type="number" step="0.1" name="cost_lakh" value="{cost_lakh}" required>

                <button type="submit">Check Recommended Scheme</button>

                <div class="result-box">
                    <div class="result-title">{rec["scheme_name"]}</div>
                    <div class="meta">{rec["message"]}</div>
                    <div class="meta"><strong>Max Limit:</strong> {rec["max_limit"]} | <strong>Interest:</strong> {rec["interest_rate"]}% p.a.</div>
                    <div class="meta"><strong>Loan Cover:</strong> {rec["cover_percent"]}% | <strong>Moratorium:</strong> {rec["moratorium"]}</div>
                </div>
            </div>

            <!-- 2. SIMPLE EMI CALCULATOR -->
            <div class="card">
                <h3>2. Simple EMI Calculator</h3>
                <label>Total Project Cost (in Rs.)</label>
                <input type="number" step="1000" name="emi_cost" value="{emi_cost}" required>

                <label>Annual Interest Rate (%)</label>
                <input type="number" step="0.5" name="emi_rate" value="{emi_rate}" required>

                <label>Repayment Tenure (Years)</label>
                <input type="number" step="1" min="1" max="15" name="emi_years" value="{emi_years}" required>

                <button type="submit">Calculate Monthly EMI</button>

                <div class="emi-box">
                    <div class="result-title" style="color:#1c8c94;">Monthly EMI: Rs. {emi_res["monthly_emi"]:,}</div>
                    <div class="meta"><strong>90% NSFDC Loan Cover:</strong> Rs. {emi_res["loan_principal"]:,}</div>
                    <div class="meta"><strong>Total Interest Payable:</strong> Rs. {emi_res["total_interest"]:,}</div>
                    <div class="meta"><strong>Total Repayment ({emi_res["months"]} months):</strong> Rs. {emi_res["total_payment"]:,}</div>
                </div>
            </div>
        </div>
    </form>

    <div class="footer">A clear bridge between people and opportunities</div>

</body>
</html>"""


# ==========================================
# 4. STANDARD PYTHON WEB SERVER
# ==========================================
class YojanaSetuHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        purpose = params.get("purpose", ["business"])[0]
        income = params.get("income", ["2.5"])[0]
        cost_lakh = params.get("cost_lakh", ["1.0"])[0]

        emi_cost = params.get("emi_cost", ["100000"])[0]
        emi_rate = params.get("emi_rate", ["6.5"])[0]
        emi_years = params.get("emi_years", ["3"])[0]

        html = render_page(purpose, income, cost_lakh, emi_cost, emi_rate, emi_years)

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    def log_message(self, format, *args):
        return  # Keep console clean


if __name__ == "__main__":
    PORT = 8000
    server = HTTPServer(("localhost", PORT), YojanaSetuHandler)
    url = f"http://localhost:{PORT}"
    print(f"YojanaSetu Python Server running at {url}")
    print("Press Ctrl+C to stop.")
    try:
        webbrowser.open(url)
    except Exception:
        pass
    server.serve_forever()