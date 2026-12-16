# Time Series Modelling, Time Series Data, Time Series Components, Trend, Seasonal ... - Revision

- **Subject:** AML - E (Advanced Machine Learning)
- **Type:** Lecture revision quiz
- **Date:** 24 Sep 2026
- **Questions:** 8
- **Original link:** https://my.newtonschool.co/course/pz6ryvtph9zi/assessment/lx7nfx33nfqj
- **Quiz list page:** https://my.newtonschool.co/course/fj2b9gt1im6q/details?tab=course&subTab=Quiz&subject=pz6ryvtph9zi
- **Portal topic tags:** Time Series Data, Lags, Auto Regression Model, Autocorrelation Function, Partial Autocorrelation Function, Seasonality

---

## Questions

### Question 1/8

In classical Machine Learning models such as Linear Regression, why does shuffling the order of rows in a dataset of house prices not change the model's predictions?

- **A.** Because the observations are assumed to be Independent and Identically Distributed (I.I.D.), so the order of rows does not matter
- **B.** Because Linear Regression automatically re-sorts the data by timestamp before training
- **C.** Because house price datasets always contain a hidden time column
- **D.** Because shuffling only affects classification models, not regression models

---

### Question 2/8

Why can standard Cross-Validation techniques like K-Fold cause a problem when applied directly to time series data?

- **A.** K-Fold requires more computational power than time series models can handle
- **B.** K-Fold only works when the dataset has fewer than 100 rows
- **C.** A random split could train on data from a later time (e.g. 2026) to predict an earlier time (e.g. 2024), violating the arrow of time and causing data leakage
- **D.** K-Fold cannot be used on any dataset that contains a timestamp column

---

### Question 3/8

What does the 'Seasonality' component of a time series represent?

- **A.** The long-term upward or downward trajectory of the data
- **B.** Short-term, repeating cycles tied to specific timeframes, such as electricity usage dropping every weekend
- **C.** A constant intercept added to every observation
- **D.** The unpredictable forecast error at a single time step

---

### Question 4/8

In Time Series forecasting, what is a 'Lag'?

- **A.** The constant intercept term in a regression equation
- **B.** The random shock or forecast error at the current time step
- **C.** A past observation, such as yesterday's value being Lag 1 (t-1) and the value from a week ago being Lag 7 (t-7)
- **D.** The correlation between two unrelated variables like Height and Weight

---

### Question 5/8

What is the Auto Regression equation of order p, denoted AR(p)?

- **A.** y_t = c + \epsilon_t + \theta_1 \epsilon_{t-1} + \dots + \theta_q \epsilon_{t-q}
- **B.** y'_{t} = y_{t} - y_{t-1}
- **C.** y_t = c \times \phi_1 y_{t-1}
- **D.** y_t = c + \phi_1 y_{t-1} + \phi_2 y_{t-2} + \dots + \phi_p y_{t-p} + \epsilon_{t}

---

### Question 6/8

The Autocorrelation Function (ACF) at lag k measures the correlation between the original series <inlineMath>y_t</inlineMath> and the shifted series <inlineMath>y_{t-k}</inlineMath>, yielding a value between -1 and +1. What does a value near -1 indicate?

- **A.** No linear relationship at that lag
- **B.** The current value is identical to its value k steps ago
- **C.** A strong negative correlation: when the past went up, today tends to go down, i.e. mean-reverting behavior
- **D.** The autoregressive order p must equal k

---

### Question 7/8

What happens if the Auto Regression order p is set far too high, such as p = 365, when forecasting tomorrow's temperature?

- **A.** The model becomes overly complex, slow, and likely overfits by learning useless noise from a random day many months ago
- **B.** The model becomes too simple and misses all weekly patterns
- **C.** The model is guaranteed to become perfectly stationary
- **D.** The AR model automatically converts into an MA model

---

### Question 8/8

Today's temperature is highly correlated with yesterday's, and yesterday's was highly correlated with the day before yesterday. Standard Autocorrelation shows that today is correlated with the day before yesterday as well. Why might this be a 'ripple effect' rather than a direct relationship, and which tool addresses this?

- **A.** It is a genuine direct relationship, and both ACF and PACF would show the same value
- **B.** The relationship is caused entirely by seasonality, and neither ACF nor PACF can measure it
- **C.** The day before yesterday may only influence today indirectly by first influencing yesterday; PACF addresses this by removing the effect of the intermediate lag to isolate the direct relationship
- **D.** This ripple effect can only be removed by increasing the MA order q

---

## Topics covered

**Syllabus units:** 4.1 Time Series Foundations — Components, Lags, ACF & PACF; 4.2 Forecasting with AR & MA Models

- IID assumption in classical ML vs ordered time series data, Q1
- Why random K-fold leaks the future in time series, Q2
- Seasonality and lags, Q3, Q4
- ACF values near −1, Q6
- PACF and the indirect "ripple" effect, Q8
- AR(p) equation, Q5
- Effect of setting the AR order p far too high, Q7
