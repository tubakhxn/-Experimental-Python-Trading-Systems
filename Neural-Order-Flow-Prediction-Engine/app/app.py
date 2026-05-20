st.set_page_config(page_title="Neural Order Flow Prediction Engine", layout="wide", page_icon="📈")
st.markdown("""
    <style>
    body {background: #181c20; color: #e0e0e0;}
    .stApp {background: linear-gradient(135deg, #181c20 80%, #1f2630 100%);}
    .block-container {backdrop-filter: blur(8px); background: rgba(24,28,32,0.7); border-radius: 18px;}
    .css-1aumxhk {background: #23272e;}
    </style>
    """, unsafe_allow_html=True)
st.title("Neural Order Flow Prediction Engine")
st.write("Cinematic, research-grade dashboard for order flow imbalance prediction.")
data = get_synthetic_orderbook()
ofi, imbalance = calculate_ofi(order_book)
pred, conf = ml_predict(ofi, imbalance)
st.caption("""Neon, glassmorphism, and smooth animations for quant research reels.\nAll data is synthetic if live feeds fail.")

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objs as go
from utils.ofi import calculate_ofi, simulate_order_book, ml_predict
from data.synthetic import get_synthetic_orderbook

# Auto-install dependencies if missing
try:
    import sklearn
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'scikit-learn'])
    import sklearn

def run_app():
    st.set_page_config(page_title="Neural Order Flow Prediction Engine", layout="wide", page_icon="📈")
    st.markdown("""
        <style>
        body {background: #181c20; color: #e0e0e0;}
        .stApp {background: linear-gradient(135deg, #181c20 80%, #1f2630 100%);}
        .block-container {backdrop-filter: blur(8px); background: rgba(24,28,32,0.7); border-radius: 18px;}
        .css-1aumxhk {background: #23272e;}
        </style>
        """, unsafe_allow_html=True)

    st.title("Neural Order Flow Prediction Engine")
    st.write("Cinematic, research-grade dashboard for order flow imbalance prediction.")

    # Simulate or load order book
    data = get_synthetic_orderbook()
    order_book = simulate_order_book(data)
    ofi, imbalance = calculate_ofi(order_book)
    pred, conf = ml_predict(ofi, imbalance)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Live Order Book Heatmap")
        fig = go.Figure(data=go.Heatmap(z=order_book, colorscale='Viridis'))
        fig.update_layout(paper_bgcolor='#181c20', plot_bgcolor='#181c20', font_color='#e0e0e0', margin=dict(l=0, r=0, t=30, b=0))
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Prediction Confidence")
        st.metric("Next Move", "⬆️" if pred > 0 else "⬇️", delta=f"{conf*100:.1f}%")
        st.progress(conf)
        st.write(f"Order Flow Imbalance: {ofi:.2f}")
        st.write(f"Bid/Ask Imbalance: {imbalance:.2f}")

    st.caption("""Neon, glassmorphism, and smooth animations for quant research reels.\nAll data is synthetic if live feeds fail.")