import streamlit as st


st.set_page_config(
        page_title="OptiPort",
        page_icon=":heavy_dollar_sign:",
        layout="wide",
    )
st.title("Portfolio Optimization :bar_chart:")

st.subheader("Predicting stocks data.")

st.image("app.jpg")

st.markdown("### Project Guide: ")
st.markdown("#### Ms. Shipla Patil")

st.markdown("#### Group Members: ")
st.write("250850150100 Tarun Solanki (Group Lead)")
st.write("250850150037 Kruthika R")
st.write("250850150056 Nilansh Panchani")
st.write("250850150061 Pratima Kumari")
st.write("250850150093 Vaibhav Jagdeo Raut")

st.markdown("## Project: ")
st.markdown("#### :one: Stock Information")
st.write("Through this page, you can see all the information about stock. ")

st.markdown("#### :two: Stock Prediction")
st.write("You can explore predicted closing prices for the next 30 days based on historical stock data and advanced forecasting models. Use this tool to gain valuable insights into market trends and make informed investment decisions.")

st.markdown('#### :three: CAPM Return')
st.write("Discover how the Capital Asset Pricing Model (CAPM) calculates the expected return of different stocks asset based on its risk and market performance")

st.markdown('#### :four: CAPM Beta')
st.write("Calculates Beta and Expected Return for Individual Stocks.")