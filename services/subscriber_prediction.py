from sklearn.linear_model import LinearRegression
import numpy as np

def predict_subscribers(current_subscribers):

    X = np.array([
        1,2,3,4,5,6,7
    ]).reshape(-1,1)

    y = np.array([
        current_subscribers * 0.97,
        current_subscribers * 0.975,
        current_subscribers * 0.98,
        current_subscribers * 0.985,
        current_subscribers * 0.99,
        current_subscribers * 0.995,
        current_subscribers
    ])

    model = LinearRegression()

    model.fit(X,y)

    future_day = np.array([[30]])

    prediction = model.predict(
        future_day
    )

    return int(prediction[0])