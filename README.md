# NekoNook

KLWIC Business Analytics Hackathon
Theme: Empowering MSMEs through Data-Driven Intelligence

Basic Details
Team Name: CodeStorm

Team Members:

Malavika A - Adi Shankara \n
Dhina Jobby - Adi Shankara
Hosted Project Link (if available): [Link]

Project Description
NekoNook Intelligence is a web dashboard that helps a small business make decisions from its own data instead of guesswork. It is demonstrated on a Japanese-style gaming café, using 180 days of synthetic booking, sales, inventory and feedback data.

Problem Statement
Small businesses collect data but rarely have the tools or skills to analyse it, so pricing, stock and marketing decisions are often made on intuition.

Proposed Solution
[How does your solution address the problem? What makes it different?]

Key Features
1: Overview: revenue, profit, bookings, monthly trends, room performance and popular games.
2: Demand forecasting: predicts revenue and booked room-hours for the next 7, 14 or 30 days.
3: Peak-time analysis: shows busy and quiet slots by day and start time.
4: Inventory: tracks stock cover and margins, and suggests when to order or pause.
5: Customer insights: groups customers by visits, spending and recency, and summarises feedback.
6: Advisor: gives recommendations and a what-if tool for testing weekday discounts.

Technical Details
Languages: Python, HTML, CSS, JavaScript
Frameworks and Libraries: pandas, NumPy, scikit-learn, openpyxl, Google Fonts. No front-end framework is used, and charts are drawn with SVG and CSS.
Database and Tools: No database. The data is read from a synthetically created Excel (.xlsx) file. GitHub is used for hosting the code.
System Architecture
Excel dataset
      ↓
build.py (cleaning, analysis, forecasting, clustering)
      ↓
Results as JSON, inserted into template.html
      ↓
index.html (interactive dashboard in the browser)

Data Analytics and AI

Dataset: NekoNook Gaming Café Intelligence, a synthetic hackathon dataset covering 1 July to 27 December 2026. It includes bookings, customers, rooms, games, snack sales, inventory, operations and feedback. It contains no real customer records.
Data analysis: Python summarises revenue, profit, room use, peak slots, game popularity, stock levels and customer behaviour.
AI and forecasting: Linear regression on trend and day of week forecasts demand, and k-means forms four customer groups. Forecasts were tested on the last 28 days, held out from training. Error (WAPE) was 10.3% for total revenue, 12.5% for room revenue and 7.4% for booked room-hours, all better than repeating the previous week.
Insights and recommendations:
Snacks are heavily overstocked, so pause reorders.
Room use is about 34% on weekdays and 49% on weekends, so trial weekday offers.
22 customers are slipping away, so send comeback offers.
Cancellations and no-shows total 204, so test reminders and deposits.

Business Impact

The dashboard shows owners where money is tied up, when rooms sit empty and which customers need attention. This can help reduce excess stock and raise weekday revenue, though these gains have not been tested in a real business.

It is feasible because it uses free tools and static hosting. It can be adapted to other MSMEs, but each new data format needs changes to build.py.

Installation and Setup
Requires Python 3 and a web browser.

Installation:

pip install pandas numpy scikit-learn openpyxl

Run:

python build.py

Then open index.html. Keep NekoNook_Gaming_Cafe_Hackathon_Dataset.xlsx and template.html in the same folder as build.py. No API keys or other configuration are needed.

Screenshots
Dashboard [Brief description of the dashboard.]

Key Feature [Brief description of the feature.]

Project Demo
[Demo video link, if available.]

Team Contributions
