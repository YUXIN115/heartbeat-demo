import streamlit as st
import numpy as np
import pandas as pd
import time
from datetime import datetime

st.set_page_config(
    page_title="心跳包可视化",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ 实时心跳包数据可视化")
st.caption("基于 Streamlit + GitHub")

# 侧边栏
st.sidebar.header("参数设置")
heart_rate = st.sidebar.slider("基础心率 (BPM)", 40, 180, 75)
noise = st.sidebar.slider("噪声强度", 0.0, 3.0, 0.5)
speed = st.sidebar.slider("更新间隔(秒)", 0.1, 1.0, 0.2)

# 初始化数据
if "data" not in st.session_state:
    st.session_state.data = []

# 生成心跳信号
def heartbeat(t, bpm, noise):
    f = bpm / 60
    v = np.sin(2 * np.pi * f * t)
    v += 0.5 * np.sin(4 * np.pi * f * t)
    v += noise * np.random.randn()
    return v

# 占位刷新
chart = st.empty()
metrics = st.empty()

while True:
    t = time.time()
    now = datetime.now()
    val = heartbeat(t, heart_rate, noise)

    st.session_state.data.append({
        "time": now,
        "value": val
    })

    # 最多保留100条
    if len(st.session_state.data) > 100:
        st.session_state.data.pop(0)

    df = pd.DataFrame(st.session_state.data)

    with chart.container():
        st.subheader("📈 心跳波形")
        st.line_chart(df, x="time", y="value", use_container_width=True)

    with metrics.container():
        c1, c2, c3 = st.columns(3)
        c1.metric("当前心跳值", round(val, 3))
        c2.metric("数据点数", len(df))
        c3.metric("设定心率", heart_rate)

    time.sleep(speed)
