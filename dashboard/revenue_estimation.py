import streamlit as st


def show_revenue_estimation(total_views):

    st.subheader(
        "💰 Revenue Estimation"
    )

    CPM = 3.5

    yearly_revenue = (
        total_views / 1000
    ) * CPM

    monthly_revenue = (
        yearly_revenue / 12
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Estimated Monthly Revenue",
            f"${monthly_revenue:,.2f}"
        )

    with col2:

        st.metric(
            "Estimated Yearly Revenue",
            f"${yearly_revenue:,.2f}"
        )

    st.info(
        "Revenue is estimated using CPM = $3.5"
    )