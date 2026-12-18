<h1 align="center">🌾 AI Kisan Assistant: Smart Crop Recommendation System</h1>

<p align="center">
  <b>Location-based crop recommendations, live weather, cost and profit forecasting, and a Marathi/English chatbot for farmers.</b><br>
  A seminar project built with Python and Streamlit.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/Plotly-Charts-3F4F75?logo=plotly&logoColor=white" alt="Plotly">
  <img src="https://img.shields.io/badge/OpenWeatherMap-API-EB6E4B" alt="OpenWeatherMap">
</p>

<hr>

<h2>📑 Table of Contents</h2>

<ol>
  <li><a href="#overview">Overview</a><br></li>
  <li><a href="#problem">Problem Statement</a><br></li>
  <li><a href="#features">Features</a><br></li>
  <li><a href="#tools">Tools I Used</a><br></li>
  <li><a href="#design">System Design</a><br></li>
  <li><a href="#results">Results and Discussion</a><br></li>
  <li><a href="#limits">Limitations</a><br></li>
  <li><a href="#future">Future Scope</a><br></li>
  <li><a href="#run">How to Run This Project</a><br></li>
  <li><a href="#acknowledgements">Acknowledgements</a><br></li>
  <li><a href="#conclusion">Conclusion</a></li>
</ol>

<hr>

<h1 id="overview">🔎 Overview</h1>

<h3>Welcome to AI Kisan Assistant.</h3>

<p>
Agriculture is the backbone of the Indian economy, yet many farmers choose crops using traditional methods and have limited access to real-time data.
<b>AI Kisan Assistant</b> helps farmers make better decisions. A farmer enters a location and gets
<b>live weather</b>, <b>crop suggestions with sowing seasons</b>, a <b>cost and profit forecast</b>, and answers from a <b>chatbot in Marathi and English</b>,
all in one simple web dashboard.
</p>

<br>

<h1 id="problem">📌 Problem Statement</h1>

<p>
Indian farmers often rely on traditional crop selection, which leads to poor yields.
They lack real-time weather data, scientific crop recommendations and cost forecasts, and the absence of regional language support widens the technology gap.
This project combines live weather APIs, a crop advisor and a multi-language chatbot so that farmers can plan with more confidence and improve profitability.
</p>

<br>

<h1 id="features">✨ Features</h1>

<table align="center">
  <thead>
    <tr><th align="left">Module</th><th align="left">What it does</th></tr>
  </thead>
  <tbody>
    <tr><td><b>🌦️ Live Weather</b></td><td>Shows temperature, conditions, wind speed, humidity, rainfall and pressure for any city in India (OpenWeatherMap API). A fallback logic keeps the app running if the API is down.</td></tr>
    <tr><td><b>🌱 Crop Recommendation</b></td><td>Suggests crops and sowing seasons for the selected state and district, using ICAR state-wise crop data and the current weather.</td></tr>
    <tr><td><b>💰 Cost &amp; Profit Forecasting</b></td><td>Calculates total cost, expected revenue, net profit and profit percentage using government MSP rates and state-wise production costs.</td></tr>
    <tr><td><b>📊 Financial Visualization</b></td><td>Plotly bar chart comparing investment with expected revenue.</td></tr>
    <tr><td><b>💬 Multi-language Chatbot</b></td><td>Answers questions about weather, crops, soil, water needs and costs in Marathi and English, using the user's location.</td></tr>
    <tr><td><b>🏛️ Government Data</b></td><td>Section for government crop and price data.</td></tr>
  </tbody>
</table>

<br>

<h1 id="tools">🛠️ Tools I Used</h1>

<table align="center">
  <thead>
    <tr><th align="left">Tool</th><th align="left">Purpose</th></tr>
  </thead>
  <tbody>
    <tr><td><b>🐍 Python</b></td><td>Main programming language</td></tr>
    <tr><td><b>🖥️ Streamlit</b></td><td>Web interface with tab-based navigation</td></tr>
    <tr><td><b>🐼 Pandas &amp; NumPy</b></td><td>Data handling and calculations</td></tr>
    <tr><td><b>📈 Plotly</b></td><td>Interactive charts</td></tr>
    <tr><td><b>🌐 OpenWeatherMap API</b></td><td>Live weather data</td></tr>
    <tr><td><b>🔥 Firebase</b></td><td>Data storage</td></tr>
    <tr><td><b>🤖 Gemini AI</b></td><td>Chatbot responses</td></tr>
    <tr><td><b>🔀 Git &amp; GitHub</b></td><td>Version control and sharing the project</td></tr>
  </tbody>
</table>

<br>

<h1 id="design">🧱 System Design</h1>

<h2>1️⃣ System Architecture</h2>

<p>
The system has three layers: the <b>farmer's input</b> through the user interface, <b>processing</b> with external data (weather, crop and price data),
and <b>output</b> on an interactive dashboard with crop recommendation, cost forecasting and the chatbot.
</p>

<p align="center">
  <img src="images/1_system_architecture.png" width="750" alt="System architecture of AI Kisan Assistant">
</p>
<p align="center"><i>System architecture of AI Kisan Assistant.</i></p>

<h2>2️⃣ Database Schema</h2>

<p>
The schema stores <b>Farmer</b> profiles, <b>Weather_Data</b>, <b>Crop_Info</b>, <b>Cost_Forecasting</b>, <b>Chat_History</b> and <b>Recommendation Result</b>.
</p>

<p align="center">
  <img src="images/2_database_schema.png" width="750" alt="Database schema design">
</p>
<p align="center"><i>Database schema design.</i></p>

<br>

<h1 id="results">📈 Results and Discussion</h1>

<h2>1️⃣ Home Dashboard</h2>
<p>
The home page is the central hub. The sidebar gives quick access to Live Weather, Crop Recommendation, Cost Forecasting, Smart Chatbot and Government Data.
</p>
<p align="center">
  <img src="images/3_home_dashboard.png" width="850" alt="Home dashboard">
</p>
<p align="center"><i>Home dashboard with navigation and feature cards.</i></p>

<hr>

<h2>2️⃣ Live Weather Module</h2>
<p>
For Pune, the module showed <b>25.8°C</b>, overcast clouds, wind speed <b>1.4 km/h</b>, humidity <b>72%</b>, rainfall <b>0 mm</b> and pressure <b>1007 hPa</b>.
</p>
<p align="center">
  <img src="images/4_live_weather.png" width="850" alt="Live weather module">
</p>
<p align="center"><i>Live weather for any city in India.</i></p>

<hr>

<h2>3️⃣ Crop Recommendation</h2>
<p>
For <b>Maharashtra, Pune</b>, the system suggested <b>Cotton</b> (April–November), <b>Soybean</b> (June–October), <b>Pulses</b> (October–March) and <b>Sugarcane</b> (year-round), with the live weather shown beside the result.
</p>
<p align="center">
  <img src="images/5_crop_recommendation.png" width="850" alt="Crop recommendation interface">
</p>
<p align="center"><i>State-wise crop suggestions with sowing seasons.</i></p>

<hr>

<h2>4️⃣ Cost Forecasting</h2>
<p>
Example: <b>Wheat</b> on <b>10.37 hectares</b> in Pune, Maharashtra.
</p>

<table align="center">
  <thead>
    <tr><th align="left">Measure</th><th align="left">Value</th></tr>
  </thead>
  <tbody>
    <tr><td>Total cost</td><td>₹435,540</td></tr>
    <tr><td>Expected revenue</td><td>₹1,061,629</td></tr>
    <tr><td>Net profit</td><td>₹626,089</td></tr>
    <tr><td>Cost per hectare</td><td>₹42,000</td></tr>
    <tr><td>MSP rate</td><td>₹2,275 per quintal</td></tr>
    <tr><td>Profit percentage</td><td>143.8%</td></tr>
  </tbody>
</table>

<p align="center">
  <img src="images/6_cost_forecasting.png" width="850" alt="Cost forecasting dashboard">
</p>
<p align="center"><i>Cost forecasting for wheat.</i></p>

<hr>

<h2>5️⃣ Financial Visualization</h2>
<p>
A Plotly bar chart compares <b>investment</b> (red) with <b>expected revenue</b> (green), so a farmer can see the financial picture at a glance.
</p>
<p align="center">
  <img src="images/7_cost_vs_revenue_chart.png" width="850" alt="Cost vs revenue projection chart">
</p>
<p align="center"><i>Cost vs revenue projection.</i></p>

<hr>

<h2>6️⃣ Multi-language Chatbot</h2>
<p>
The chatbot greets the user, replies in <b>Marathi</b> to a question about sugarcane water needs in Latur, and replies in <b>English</b> to a question about the cotton MSP.
Where it does not have exact data (the cotton MSP), it says so and points to official sources, instead of inventing a number.
</p>

<p align="center">
  <img src="images/8_chatbot_greeting.png" width="850" alt="Chatbot greeting in Marathi">
</p>
<p align="center"><i>Chatbot greeting.</i></p>

<p align="center">
  <img src="images/9_chatbot_marathi_water.png" width="850" alt="Chatbot answer in Marathi about water needs">
</p>
<p align="center"><i>Marathi answer about water needs for sugarcane.</i></p>

<p align="center">
  <img src="images/10_chatbot_msp_english.png" width="850" alt="Chatbot answer in English about MSP">
</p>
<p align="center"><i>English answer about the cotton MSP, with safe guidance when exact data is missing.</i></p>

<br>

<h1 id="limits">⚠️ Limitations</h1>

<ol>
  <li><b>Internet needed:</b> the app depends on stable connectivity.</li>
  <br>
  <li><b>External data:</b> accuracy depends on the weather API and government data sources.</li>
  <br>
  <li><b>Regional detail:</b> it may not capture very local farming practices.</li>
  <br>
  <li><b>Languages:</b> only Marathi and English for now.</li>
</ol>

<br>

<h1 id="future">🚀 Future Scope</h1>

<ol>
  <li><b>Voice-enabled chatbot</b> with regional languages.</li>
  <br>
  <li><b>Pest and disease forecasting</b> with prediction models.</li>
  <br>
  <li><b>Mobile app</b> for Android and iOS.</li>
  <br>
  <li><b>Personalized crop planning</b> using land area, crop history and water availability.</li>
  <br>
  <li><b>Soil type detection from photos</b> with a CNN (clay, sand, loam).</li>
</ol>

<br>

<h1 id="run">▶️ How to Run This Project</h1>

<ol>
  <li>Clone the repository and open the folder.</li>
  <br>
  <li>Install the requirements:</li>
</ol>

```bash
pip install streamlit pandas numpy plotly requests
```

<ol start="3">
  <li>Get a free API key from <a href="https://openweathermap.org/api">OpenWeatherMap</a> and add it to your environment or Streamlit secrets. <b>Never upload your API key to GitHub.</b></li>
  <br>
  <li>Run the app:</li>
</ol>

```bash
streamlit run app.py
```

<h3>📁 Project Structure</h3>

```text
📦 ai-kisan-assistant-crop-recommendation
 ┣ 📂 images/                  # Report figures used in this README
 ┣ 📄 app.py                   # Streamlit application
 ┣ 📄 requirements.txt
 ┣ 📄 Seminar_Report.pdf       # Full seminar report
 ┗ 📄 README.md
```

<br>

<h1 id="acknowledgements">🙏 Acknowledgements</h1>

<p>
This project was developed as a seminar project at the Department of AI &amp; DS, Marathwada Mitra Mandal's College of Engineering, Pune (Savitribai Phule Pune University),
under the guidance of <b>Mrs. Abhilasha Shinde</b>.
Thanks to the Streamlit, Firebase, OpenWeatherMap and Plotly communities.
</p>

<br>

<h1 id="conclusion">✅ Conclusion</h1>

<p>
AI Kisan Assistant brings weather, crop advice, cost forecasting and a local-language chatbot into one easy dashboard.
It supports data-driven farming, and it can grow with features such as voice queries, pest forecasting and a mobile app.
</p>

<hr>

<p align="center">⭐ If you found this project useful, please consider giving it a star!</p>
