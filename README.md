![Ishan Titarmare · AI & ML Engineer](https://raw.githubusercontent.com/ishantitarmare2-hue/ishantitarmare2-hue/866cf5bfdf2faec62108337321d95b4519832e62/profile.svg)

I’m an **AI & ML engineer** based in **Nagpur, India**. I build predictive models in Python and turn their outputs into tools people can use. My current focus is predictive maintenance for small businesses that share industrial equipment.

## Featured project · [Smart Automation](https://github.com/ishantitarmare2-hue/Predictive-Maintenance-Smart-Automation-)

**Which machines are most likely to fail in the next seven days?**

I trained a random forest on simulated equipment readings to estimate failure risk. The Streamlit dashboard helps operators prioritise inspections and divide maintenance costs based on machine usage.

| Stage | Approach |
| --- | --- |
| Data | Generate labelled sensor and usage records with NumPy and pandas |
| Training | Fit 300 decision trees with balanced class weights in scikit-learn |
| Evaluation | Preserve the failure rate in an 80/20 split and measure ROC-AUC on the held-out data |
| Application | Display risk estimates and maintenance schedules with Streamlit and Plotly |

[Data generator](https://github.com/ishantitarmare2-hue/Predictive-Maintenance-Smart-Automation-/blob/main/generate_data.py) · [Model training and evaluation](https://github.com/ishantitarmare2-hue/Predictive-Maintenance-Smart-Automation-/blob/main/train_model.py) · [Dashboard code](https://github.com/ishantitarmare2-hue/Predictive-Maintenance-Smart-Automation-/blob/main/app.py)

## More work

**[Used-phone price prediction](https://github.com/ishantitarmare2-hue/ML_Webinar/tree/main/phone_price_predictor) · ML coursework**  
A regression exercise using 34 used-phone listings. I explored categorical encoding, feature scaling and how to interpret mean absolute error in the context of resale prices.

**[Saffron House](https://github.com/ishantitarmare2-hue/saffron-house) · Software engineering**  
A restaurant ordering system that connects diners, kitchen staff and the front desk. I built the app with Python, Flask and PostgreSQL and automated signed Android releases with GitHub Actions.

[Open Saffron House](https://saffron-house-2kro.onrender.com/) · [Android releases](https://github.com/ishantitarmare2-hue/saffron-house/releases/latest) · [More ML exercises](https://github.com/ishantitarmare2-hue/ML_Webinar)
