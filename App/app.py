import streamlit as st
import pandas as pd
import joblib
import os

# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------

st.set_page_config(
    page_title="E-Commerce Analytics & Sales Prediction",
    page_icon="🛒",
    layout="wide"
)

# ---------------------------------------------------
# LOAD MODEL FILES
# ---------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "sales_prediction_model.pkl"
)

ENCODER_PATH = os.path.join(
    BASE_DIR,
    "models",
    "label_encoders.pkl"
)

FEATURE_PATH = os.path.join(
    BASE_DIR,
    "models",
    "feature_names.pkl"
)

model = joblib.load(MODEL_PATH)
label_encoders = joblib.load(ENCODER_PATH)
feature_names = joblib.load(FEATURE_PATH)


# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

with st.sidebar:
    st.title("🛒 Navigation")

    st.info(
        """
        **E-Commerce Analytics & Sales Prediction**

        This application uses a Machine Learning model
        to predict expected revenue based on customer,
        product, pricing and market-related factors.
        """
    )

    st.divider()

    st.subheader("🤖 Model Information")

    st.write("**Prediction Type:** Regression")
    st.write("**Target:** Revenue")
    st.write("**Models Tested:**")
    st.write("- Linear Regression")
    st.write("- Random Forest")


# ---------------------------------------------------
# MAIN HEADER
# ---------------------------------------------------

st.title("🛒 E-Commerce Analytics & Sales Prediction")

st.write(
    "Use the information below to predict the expected revenue "
    "for an e-commerce scenario."
)

st.divider()


# ---------------------------------------------------
# ABOUT SECTION
# ---------------------------------------------------

st.subheader("📊 Revenue Prediction")

st.info(
    """
    Enter customer, product, pricing, and market details.
    The trained Machine Learning model will analyze these
    factors and estimate the expected revenue.
    """
)


# ---------------------------------------------------
# INPUT SECTIONS
# ---------------------------------------------------

customer_col, product_col, market_col = st.columns(3)


# CUSTOMER DETAILS

with customer_col:

    st.subheader("👤 Customer Details")

    zone = st.selectbox(
        "Zone",
        label_encoders["zone"].classes_
    )

    customer_gender = st.selectbox(
        "Customer Gender",
        label_encoders["customer_gender"].classes_
    )

    customer_age = st.number_input(
        "Customer Age",
        min_value=1,
        max_value=100,
        value=25
    )


# PRODUCT DETAILS

with product_col:

    st.subheader("📦 Product & Pricing")

    category = st.selectbox(
        "Product Category",
        label_encoders["category"].classes_
    )

    brand_type = st.selectbox(
        "Brand Type",
        label_encoders["brand_type"].classes_
    )

    base_price = st.number_input(
        "Base Price (₹)",
        min_value=0.0,
        value=1000.0,
        step=100.0
    )

    discount_percent = st.number_input(
        "Discount Percentage",
        min_value=0.0,
        max_value=100.0,
        value=10.0,
        step=1.0
    )


# MARKET DETAILS

with market_col:

    st.subheader("📈 Market Conditions")

    sales_event = st.selectbox(
        "Sales Event",
        label_encoders["sales_event"].classes_
    )

    competition_intensity = st.selectbox(
        "Competition Intensity",
        label_encoders["competition_intensity"].classes_
    )

    inventory_pressure = st.selectbox(
        "Inventory Pressure",
        label_encoders["inventory_pressure"].classes_
    )


# ---------------------------------------------------
# PREDICTION SECTION
# ---------------------------------------------------

st.divider()

st.subheader("🔮 Revenue Prediction")

predict_button = st.button(
    "Predict Revenue",
    use_container_width=True
)


if predict_button:

    # Convert user inputs into the same format
    # used while training the model

    input_data = pd.DataFrame({

        "zone": [
            label_encoders["zone"].transform([zone])[0]
        ],

        "category": [
            label_encoders["category"].transform([category])[0]
        ],

        "brand_type": [
            label_encoders["brand_type"].transform([brand_type])[0]
        ],

        "customer_gender": [
            label_encoders["customer_gender"].transform(
                [customer_gender]
            )[0]
        ],

        "customer_age": [
            customer_age
        ],

        "base_price": [
            base_price
        ],

        "discount_percent": [
            discount_percent
        ],

        "sales_event": [
            label_encoders["sales_event"].transform(
                [sales_event]
            )[0]
        ],

        "competition_intensity": [
            label_encoders["competition_intensity"].transform(
                [competition_intensity]
            )[0]
        ],

        "inventory_pressure": [
            label_encoders["inventory_pressure"].transform(
                [inventory_pressure]
            )[0]
        ]
    })


    # Ensure feature order matches the trained model

    input_data = input_data[feature_names]


    # Make prediction

    prediction = model.predict(input_data)[0]


    # ---------------------------------------------------
    # DISPLAY RESULT
    # ---------------------------------------------------

    st.success("Prediction completed successfully!")

    result_col1, result_col2, result_col3 = st.columns([1, 2, 1])

    with result_col2:

        st.metric(
            label="💰 Predicted Revenue",
            value=f"₹ {prediction:,.2f}"
        )


    # ---------------------------------------------------
    # INPUT SUMMARY
    # ---------------------------------------------------

    with st.expander("📋 View Processed Input Data"):

        st.dataframe(
            input_data,
            use_container_width=True
        )


# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.divider()

st.caption(
    "Built as part of the E-Commerce Analytics & Sales Prediction "
    "Data Science Project | Python • SQL • Power BI • Machine Learning • Streamlit"
)