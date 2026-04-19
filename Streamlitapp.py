import streamlit as st
import pickle
import pandas as pd

pickle_in = open("fraud_model.pkl", 'rb')
model = pickle.load(pickle_in)




def predict_fraud(amount, hour, transaction_type, merchant_category):
    input_df = pd.DataFrame({
        'amount': [amount],
        'hour': [hour],
        'transaction_type': [transaction_type],
        'merchant_category': [merchant_category]
    })
    prediction = model.predict(input_df)
    print(prediction)
    return prediction


def main():
    st.title("Fraud Detection App")
    html_temp = """
        <div style="
            background: linear-gradient(90deg, #1f77b4, #4CAF50);
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
        ">
        <h1 style="
            color: white;
            margin: 0;
            font-size: 32px;
            font-family: Arial, sans-serif;
        ">
            💳 Fraud Detection ML App
        </h1>
        <p style="
            color: #f0f0f0;
            margin-top: 8px;
            font-size: 16px;
        ">
            Detect suspicious transactions using Machine Learning
        </p>
    </div>
    """
    st.markdown(html_temp, unsafe_allow_html=True)
    amount = st.number_input("Amount", min_value=0.0, value=0.0, step=0.1)
    hour = st.number_input("Hour (0-23)", min_value=0, max_value=23, value=12)
    transaction_type = st.text_input("Transaction type", "Type Here")
    merchant_category = st.text_input("Merchant Category", "Type Here")
    result = ""
    if st.button("Predict"):
        result=predict_fraud(amount, hour, transaction_type, merchant_category)
        if result==1:
            st.success("The output is: It is likely a FRAUD Transaction")
        else:
            st.success("The output is: Transaction is not fraud")
    if st.button("About"):
        st.text("Built by:")
        st.text("06118002724 | Bhavya")
        st.text("06318002724 | Surbani Kaur")
        st.text("06618002724 | Vani Arya")
        st.text("07118002724 | Mehul Gupta")
        st.text("07518002724 | Dheeraj Singh Negi")

if __name__== '__main__':
    main()
