import streamlit as st
import random
import json
import time
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Battery Simulation Console",
    page_icon="🔋",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for futuristic theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #0f1419 0%, #1a2332 50%, #0f1419 100%);
    }
    
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: rgba(0, 255, 136, 0.1);
        border-radius: 20px;
        border: 1px solid rgba(0, 255, 136, 0.3);
        margin-bottom: 2rem;
        backdrop-filter: blur(10px);
    }
    
    .main-title {
        font-family: 'Orbitron', monospace;
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(45deg, #00ff88, #00d4ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        color: #b8e6d1;
        font-size: 1.2rem;
        text-align: center;
        margin-bottom: 0;
    }
    
    .section-header {
        display: flex;
        align-items: center;
        font-size: 1.8rem;
        color: #00ff88;
        font-weight: 700;
        margin-bottom: 1.5rem;
        font-family: 'Orbitron', monospace;
    }
    
    .battery-icon::before {
        content: '🔋';
        margin-right: 0.5rem;
        font-size: 2rem;
    }
    
    .task-icon::before {
        content: '⚙️';
        margin-right: 0.5rem;
        font-size: 2rem;
    }
    
    .simulation-icon::before {
        content: '🧪';
        margin-right: 0.5rem;
        font-size: 2rem;
    }
    
    .cell-card {
        background: rgba(26, 35, 50, 0.8);
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 15px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .cell-card:hover {
        border-color: rgba(0, 255, 136, 0.6);
        box-shadow: 0 10px 30px rgba(0, 255, 136, 0.2);
    }
    
    .task-card {
        background: rgba(26, 35, 50, 0.8);
        border: 2px solid rgba(0, 212, 255, 0.3);
        border-radius: 15px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .task-card:hover {
        border-color: rgba(0, 212, 255, 0.6);
        box-shadow: 0 10px 30px rgba(0, 212, 255, 0.2);
    }
    
    .data-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
        gap: 1rem;
        margin-top: 1rem;
    }
    
    .data-item {
        background: rgba(0, 255, 136, 0.1);
        padding: 0.8rem;
        border-radius: 8px;
        border-left: 3px solid #00ff88;
        text-align: center;
    }
    
    .data-label {
        font-size: 0.8rem;
        color: #b8e6d1;
        margin-bottom: 0.3rem;
        font-weight: 500;
    }
    
    .data-value {
        font-size: 1.2rem;
        font-weight: 700;
        color: #e8f4fd;
        font-family: 'Orbitron', monospace;
    }
    
    .cell-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
    }
    
    .cell-name {
        font-size: 1.3rem;
        font-weight: 700;
        color: #00ff88;
        font-family: 'Orbitron', monospace;
    }
    
    .cell-type-badge {
        background: linear-gradient(45deg, #00ff88, #00d4ff);
        color: #0f1419;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 700;
        text-transform: uppercase;
        font-family: 'Orbitron', monospace;
    }
    
    .task-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
    }
    
    .task-name {
        font-size: 1.3rem;
        font-weight: 700;
        color: #00d4ff;
        font-family: 'Orbitron', monospace;
    }
    
    .task-type-badge {
        background: linear-gradient(45deg, #00d4ff, #0088ff);
        color: #0f1419;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 700;
        font-family: 'Orbitron', monospace;
    }
    
    .simulation-section {
        background: rgba(26, 35, 50, 0.8);
        border: 2px solid rgba(255, 215, 61, 0.3);
        border-radius: 15px;
        padding: 2rem;
        margin: 2rem 0;
        backdrop-filter: blur(10px);
        text-align: center;
    }
    
    .results-container {
        background: rgba(15, 20, 25, 0.9);
        border: 2px solid rgba(255, 215, 61, 0.3);
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1.5rem;
        font-family: 'Courier New', monospace;
        max-height: 500px;
        overflow-y: auto;
    }
    
    .results-title {
        color: #ffd93d;
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        font-family: 'Orbitron', monospace;
    }
    
    /* Custom Streamlit component styling */
    .stSelectbox > div > div {
        background-color: rgba(15, 20, 25, 0.8);
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 8px;
    }
    
    .stNumberInput > div > div > input {
        background-color: rgba(15, 20, 25, 0.8);
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 8px;
        color: #e8f4fd;
    }
    
    .stTextInput > div > div > input {
        background-color: rgba(15, 20, 25, 0.8);
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 8px;
        color: #e8f4fd;
    }
    
    .stButton > button {
        background: linear-gradient(45deg, #00ff88, #00d4ff);
        color: #0f1419;
        border: none;
        border-radius: 8px;
        font-weight: 700;
        font-family: 'Orbitron', monospace;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(0, 255, 136, 0.4);
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'cells_data' not in st.session_state:
    st.session_state.cells_data = {}
if 'tasks_data' not in st.session_state:
    st.session_state.tasks_data = {}
if 'simulation_results' not in st.session_state:
    st.session_state.simulation_results = None

def generate_cell_data(cell_id, cell_type):
    """Generate cell data based on type"""
    voltage = 3.2 if cell_type == "lfp" else 3.6
    min_voltage = 2.8 if cell_type == "lfp" else 3.2
    max_voltage = 3.6 if cell_type == "lfp" else 4.0
    current = 0.0
    temp = round(random.uniform(25, 40), 1)
    capacity = round(voltage * current, 2)
    
    cell_key = f"cell_{cell_id}_{cell_type}"
    return cell_key, {
        "voltage": voltage,
        "current": current,
        "temp": temp,
        "capacity": capacity,
        "min_voltage": min_voltage,
        "max_voltage": max_voltage
    }

def render_cell_card(cell_id, cell_data, cell_type):
    """Render a cell card with data"""
    st.markdown(f"""
    <div class="cell-card">
        <div class="cell-header">
            <div class="cell-name">Cell {cell_id}</div>
            <div class="cell-type-badge">{cell_type.upper()}</div>
        </div>
        <div class="data-grid">
            <div class="data-item">
                <div class="data-label">Voltage</div>
                <div class="data-value">{cell_data['voltage']}V</div>
            </div>
            <div class="data-item">
                <div class="data-label">Current</div>
                <div class="data-value">{cell_data['current']}A</div>
            </div>
            <div class="data-item">
                <div class="data-label">Temperature</div>
                <div class="data-value">{cell_data['temp']}°C</div>
            </div>
            <div class="data-item">
                <div class="data-label">Capacity</div>
                <div class="data-value">{cell_data['capacity']}Wh</div>
            </div>
            <div class="data-item">
                <div class="data-label">Min Voltage</div>
                <div class="data-value">{cell_data['min_voltage']}V</div>
            </div>
            <div class="data-item">
                <div class="data-label">Max Voltage</div>
                <div class="data-value">{cell_data['max_voltage']}V</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_task_inputs(task_id, task_type):
    """Render task input fields based on task type"""
    if task_type == "CC_CV":
        col1, col2, col3 = st.columns(3)
        with col1:
            cc_cp = st.text_input("CC/CP Value", placeholder="e.g., 5A or 10W", key=f"cccp_{task_id}")
            current = st.number_input("Current (A)", min_value=0.0, step=0.1, key=f"current_{task_id}")
        with col2:
            cv_voltage = st.number_input("CV Voltage (V)", min_value=0.0, step=0.1, key=f"cv_voltage_{task_id}")
            capacity = st.number_input("Capacity", min_value=0.0, step=0.1, key=f"capacity_{task_id}")
        with col3:
            time_seconds = st.number_input("Time (seconds)", min_value=0, key=f"time_{task_id}")
        
        return {
            "task_type": "CC_CV",
            "cc_cp": cc_cp,
            "cv_voltage": cv_voltage,
            "current": current,
            "capacity": capacity,
            "time_seconds": time_seconds
        }
    
    elif task_type == "IDLE":
        time_seconds = st.number_input("Time (seconds)", min_value=0, key=f"idle_time_{task_id}")
        return {
            "task_type": "IDLE",
            "time_seconds": time_seconds
        }
    
    elif task_type == "CC_CD":
        col1, col2 = st.columns(2)
        with col1:
            cc_cp = st.text_input("CC/CP Value", placeholder="e.g., 5A or 10W", key=f"cccd_cccp_{task_id}")
            voltage = st.number_input("Voltage (V)", min_value=0.0, step=0.1, key=f"cccd_voltage_{task_id}")
        with col2:
            capacity = st.number_input("Capacity", min_value=0.0, step=0.1, key=f"cccd_capacity_{task_id}")
            time_seconds = st.number_input("Time (seconds)", min_value=0, key=f"cccd_time_{task_id}")
        
        return {
            "task_type": "CC_CD",
            "cc_cp": cc_cp,
            "voltage": voltage,
            "capacity": capacity,
            "time_seconds": time_seconds
        }

# Main header
st.markdown("""
<div class="main-header">
    <h1 class="main-title">Battery Simulation Console</h1>
    <p class="subtitle">Advanced Battery Cell & Task Management System</p>
</div>
""", unsafe_allow_html=True)

# Battery Cell Configuration Section
st.markdown('<div class="section-header battery-icon">Battery Cell Configuration</div>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])
with col1:
    num_cells = st.number_input("Number of Cells", min_value=1, max_value=20, value=1, key="num_cells")
with col2:
    st.write("")  # Spacing
    if st.button("Generate Cells", key="generate_cells_btn"):
        st.session_state.cells_data = {}

# Generate cells
if num_cells > 0:
    cols = st.columns(min(3, num_cells))  # Max 3 columns for responsive design
    
    for i in range(num_cells):
        with cols[i % len(cols)]:
            cell_type = st.selectbox(
                f"Cell {i+1} Type",
                ["lfp", "nmc", "other"],
                key=f"cell_type_{i+1}",
                format_func=lambda x: {
                    "lfp": "LFP (Lithium Iron Phosphate)",
                    "nmc": "NMC (Nickel Manganese Cobalt)",
                    "other": "Other"
                }[x]
            )
            
            # Generate or update cell data
            cell_key, cell_data = generate_cell_data(i+1, cell_type)
            st.session_state.cells_data[cell_key] = cell_data
            
            # Render cell card
            render_cell_card(i+1, cell_data, cell_type)

# Task Configuration Section
st.markdown('<div class="section-header task-icon">Task Configuration</div>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 1])
with col1:
    num_tasks = st.number_input("Number of Tasks", min_value=1, max_value=10, value=1, key="num_tasks")
with col2:
    st.write("")  # Spacing
    if st.button("Generate Tasks", key="generate_tasks_btn"):
        st.session_state.tasks_data = {}

# Generate tasks
if num_tasks > 0:
    for i in range(num_tasks):
        task_type = st.selectbox(
            f"Task {i+1} Type",
            ["CC_CV", "IDLE", "CC_CD"],
            key=f"task_type_{i+1}",
            format_func=lambda x: {
                "CC_CV": "CC_CV (Constant Current Constant Voltage)",
                "IDLE": "IDLE",
                "CC_CD": "CC_CD (Constant Current Constant Discharge)"
            }[x]
        )
        
        # Create task card
        st.markdown(f"""
        <div class="task-card">
            <div class="task-header">
                <div class="task-name">Task {i+1}</div>
                <div class="task-type-badge">{task_type}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Render task inputs and collect data
        task_data = render_task_inputs(i+1, task_type)
        task_key = f"task_{i+1}"
        st.session_state.tasks_data[task_key] = task_data

# Simulation Control Section
st.markdown("""
<div class="simulation-section">
    <div class="section-header simulation-icon">Simulation Control</div>
</div>
""", unsafe_allow_html=True)

# Simulation button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("🟢 Start Simulation", key="simulate_btn", use_container_width=True):
        # Show loading spinner
        with st.spinner("Running simulation..."):
            time.sleep(2)  # Simulate processing time
            
            # Generate simulation results
            st.session_state.simulation_results = {
                "timestamp": datetime.now().isoformat(),
                "cells_data": st.session_state.cells_data,
                "tasks_data": st.session_state.tasks_data,
                "simulation_status": "Completed Successfully",
                "total_cells": len(st.session_state.cells_data),
                "total_tasks": len(st.session_state.tasks_data)
            }

# Display results
if st.session_state.simulation_results:
    st.markdown("""
    <div class="results-container">
        <div class="results-title">🧪 Simulation Results</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Display results in a code block
    st.code(json.dumps(st.session_state.simulation_results, indent=2), language="json")
    
    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Cells", st.session_state.simulation_results["total_cells"])
    with col2:
        st.metric("Total Tasks", st.session_state.simulation_results["total_tasks"])
    with col3:
        st.metric("Status", "✅ Success")
    with col4:
        st.metric("Runtime", "2.0s")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #b8e6d1; font-size: 0.9rem;'>"
    "Battery Simulation Console v1.0 | Built with Streamlit"
    "</div>",
    unsafe_allow_html=True
)