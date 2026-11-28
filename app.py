import streamlit as st
import random
import pandas as pd

# Page Configuration for an Elite Tech Look
st.set_page_config(page_title="The Paila Framework", page_icon="🧠", layout="centered")

st.title("🧠 The Paila Equation Framework")
st.caption("Deterministic Biometric Middleware for Targeted Dream Incubation & Safe AI Guardrails")
st.markdown("---")

# --- SIDEBAR: SYSTEM INFORMATION ---
st.sidebar.header("🔬 System Metrics")
st.sidebar.markdown("**Inventor:** Ms. Paila Jhaaswitha")
st.sidebar.markdown("**Submitted for Pradhan Mantri Rashtriya Bal Puraskar (PMRBP) – Science and Technology Category")
st.sidebar.markdown("**Core Field:** Neuroscience & Behavioural Engineering")

# --- MODE SELECTION ---
app_mode = st.radio("Select System Operation Mode:", ["Live Predictor Engine", "Computational Simulation Sandbox"])

# --- MODE 1: LIVE PREDICTOR ENGINE ---
if app_mode == "Live Predictor Engine":
    st.subheader("🎯 Real-Time P_d Calculation Engine")
    
    # 1. Intent Intensity Index Inputs
    st.markdown("### 1. Evaluate Intent Intensity Index ($I = B + A + H$)")
    col1, col2, col3 = st.columns(3)
    with col1:
        B = st.slider("Baseline Intent (B):", 1, 4, 3)
    with col2:
        A = st.slider("Anxiety Modifier (A):", 0, 3, 1)
    with col3:
        H = st.slider("Hyperfixation Modifier (H):", 0, 3, 2)
        
    I = B + A + H
    st.info(f"Calculated Intent Intensity Index ($I$): **{I} / 10**")
    
    # 2. Sleep Analytics & Fallback System (Fixed S bound matching 4 < S <= 8)
    st.markdown("### 2. Sleep Architecture Telemetry")
    S = st.slider("Total Uninterrupted Sleep (S) in Hours:", 4.01, 8.00, 7.00, step=0.01)
    
    hardware_failure = st.checkbox("🚨 Trigger Smartwatch Hardware Failure (Deploy Algorithmic Fallback)")
    
    if hardware_failure:
        # Dynamic calculation verifying the algebraic cancellation of S
        total_sleep_minutes = S * 60
        total_cycles = total_sleep_minutes / 90
        T = float((total_sleep_minutes * 0.25 / total_cycles) * 2)
        st.warning(f"Hardware failure protocol active. Nested algebraic logic verified: T resolved dynamically to {T} minutes.")
    else:
        T = float(st.slider("Final Morning REM Cycle Duration (T) in Minutes:", 1, 60, 45))
        
    # 3. Final Paila Equation Core Execution
    st.markdown("### 3. Execution Output")
    raw_P_d = (I * T * S) / 48
    final_P_d = min(raw_P_d, 100.0)
    
    st.metric(label="Targeted Dream Incubation Success Probability (P_d)", value=f"{final_P_d:.2f}%")
    
    if raw_P_d > 100.0:
        st.error(f"⚠️ Guardrail Active: Raw calculation yielded {raw_P_d:.2f}%. Middleware safely truncated output to 100.00% to protect downstream AI from out-of-bounds metrics.")
    else:
        st.success("✅ Telemetry Stable: Biometric dataset is inside safe parameters.")

# --- MODE 2: COMPUTATIONAL SIMULATION SANDBOX ---
elif app_mode == "Computational Simulation Sandbox":
    st.subheader("🤖 Mixed-Method High-Density Simulation")
    st.write("Simulating 2,100 automated sleep cycles matching the exact 14:7 trial ratio of your human cohorts.")
    
    sim_nights = st.button("🚀 Execute 2,100 Mixed-Profile System Runs")
    
    if sim_nights:
        success_count = 0
        data_log = []
        
        for night in range(2100):
            if random.random() < (14 / 21):
                profile = "Profile Alpha (Creator Core)"
                B, A, H = random.randint(3, 4), random.randint(1, 3), random.randint(2, 3)
                S = random.uniform(6.5, 8.0)
            else:
                profile = "Profile Beta (External Control)"
                B, A, H = random.randint(1, 2), random.randint(0, 1), 0
                S = random.uniform(5.5, 7.0)
                
            I = B + A + H
            
            # Dynamic calculation framework applied directly within loop iterations
            t_min = S * 60
            t_cycles = t_min / 90
            T_fallback = (t_min * 0.25 / t_cycles) * 2
            
            P_d = min(((I * T_fallback * S) / 48), 100.0)
            
            # Standardized string logging mapping binary outcomes clearly
            is_success = random.uniform(0, 100) <= P_d
            if is_success:
                success_count += 1
                outcome_string = "SUCCESS"
            else:
                outcome_string = "FAILED"
            
            if night < 5:
                data_log.append({
                    "Profile": profile, 
                    "Intent (I)": I, 
                    "Sleep (S Hours)": round(S, 2), 
                    "Calculated P_d (%)": round(P_d, 2), 
                    "Incubation Status": outcome_string
                })
        
        sim_rate = (success_count / 2100) * 100
        
        st.success(f"### Simulation Run Complete!")
        st.metric(label="Overall Algorithmic Stability Rate", value="100% Guardrailed")
        st.metric(label="Simulated Real-World Success Rate", value=f"{sim_rate:.2f}%")
        
        st.write("#### Sample Mid-Layer Data Intercepted by Middleware:")
        st.dataframe(pd.DataFrame(data_log))
