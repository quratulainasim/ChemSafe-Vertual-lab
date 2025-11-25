import streamlit as st
import time

# --- Configuration & State Initialization ---
st.set_page_config(page_title="ChemSafe Virtual Lab", page_icon="🧪", layout="centered")

# Initialize session state variables if they don't exist
if 'page' not in st.session_state:
    st.session_state.page = 'dashboard'  # Options: dashboard, simulation, completion
if 'score' not in st.session_state:
    st.session_state.score = 100
if 'step_index' not in st.session_state:
    st.session_state.step_index = 0
if 'selected_experiment' not in st.session_state:
    st.session_state.selected_experiment = None
if 'student_name' not in st.session_state:
    st.session_state.student_name = ""
if 'student_class' not in st.session_state:
    st.session_state.student_class = ""
if 'teacher_data' not in st.session_state:
    # Mock data for teacher view
    st.session_state.teacher_data = [
        {"name": "Alice Johnson", "experiment": "Acid–Base Reaction", "score": 90},
        {"name": "Bob Smith", "experiment": "Copper Sulphate Formation", "score": 100},
        {"name": "Charlie Brown", "experiment": "Precipitation Reaction", "score": 80},
    ]

# --- Experiment Data ---
EXPERIMENTS = {
    "Acid–Base Reaction": [
        {
            "instruction": "Measure 50ml of Hydrochloric Acid (HCl).",
            "warning": "Corrosive! Wear gloves and safety goggles.",
            "icon": "🧪"
        },
        {
            "instruction": "Add 2 drops of Phenolphthalein indicator.",
            "warning": None,
            "icon": "💧"
        },
        {
            "instruction": "Slowly add Sodium Hydroxide (NaOH) while stirring.",
            "warning": "Exothermic reaction! Handle beaker with care.",
            "icon": "🥣"
        },
        {
            "instruction": "Observe color change from colorless to pink.",
            "warning": None,
            "icon": "👀"
        }
    ],
    "Copper Sulphate Crystal Formation": [
        {
            "instruction": "Heat water in a beaker until it boils.",
            "warning": "Hot surface! Do not touch the beaker directly.",
            "icon": "🔥"
        },
        {
            "instruction": "Dissolve Copper Sulphate powder until saturation.",
            "warning": "Toxic if swallowed. Do not inhale dust.",
            "icon": "🔵"
        },
        {
            "instruction": "Filter the solution to remove impurities.",
            "warning": None,
            "icon": "🕸️"
        },
        {
            "instruction": "Leave solution undisturbed for cooling.",
            "warning": None,
            "icon": "❄️"
        }
    ],
    "Temperature Effect on Solubility": [
        {
            "instruction": "Prepare three beakers with water at 20°C, 40°C, and 60°C.",
            "warning": "Hot water risk! Handle 60°C water carefully.",
            "icon": "🌡️"
        },
        {
            "instruction": "Add solute to each beaker and stir.",
            "warning": None,
            "icon": "🥄"
        },
        {
            "instruction": "Measure the time taken for complete dissolution.",
            "warning": None,
            "icon": "⏱️"
        }
    ],
    "Precipitation Reaction": [
        {
            "instruction": "Pour Lead Nitrate solution into a test tube.",
            "warning": "Lead compounds are toxic. Wash hands after use.",
            "icon": "🧪"
        },
        {
            "instruction": "Add Potassium Iodide solution.",
            "warning": None,
            "icon": "🟡"
        },
        {
            "instruction": "Observe the formation of yellow precipitate.",
            "warning": None,
            "icon": "👀"
        }
    ],
    "Melting Point of Naphthalene": [
        {
            "instruction": "Fill a capillary tube with Naphthalene powder.",
            "warning": "Naphthalene is flammable. Keep away from open flame.",
            "icon": "🕯️"
        },
        {
            "instruction": "Attach tube to a thermometer and immerse in oil bath.",
            "warning": "Hot oil hazard! Wear protective gear.",
            "icon": "🌡️"
        },
        {
            "instruction": "Heat slowly and record the melting temperature.",
            "warning": None,
            "icon": "📝"
        }
    ]
}

# --- Chemical Metadata ---
CHEMICAL_METADATA = {
    "Acid–Base Reaction": [
        {"name": "Hydrochloric Acid (HCl)", "brand": "Spectrum Chemical", "link": "https://www.spectrumchemical.com/chemical/fine-chemicals?grade=Technical"},
        {"name": "Sodium Hydroxide (NaOH)", "brand": "Spectrum Chemical", "link": "https://www.spectrumchemical.com/chemical/fine-chemicals?grade=Technical"},
        {"name": "Phenolphthalein", "brand": "Spectrum Chemical", "link": "https://www.spectrumchemical.com/chemical/fine-chemicals?grade=Technical"}
    ],
    "Copper Sulphate Crystal Formation": [
        {"name": "Copper Sulphate", "brand": "Spectrum Chemical", "link": "https://www.spectrumchemical.com/chemical/fine-chemicals?grade=Technical"}
    ],
    "Temperature Effect on Solubility": [
        {"name": "Solute (Generic)", "brand": "Spectrum Chemical", "link": "https://www.spectrumchemical.com/chemical/fine-chemicals?grade=Technical"}
    ],
    "Precipitation Reaction": [
        {"name": "Lead Nitrate", "brand": "Spectrum Chemical", "link": "https://www.spectrumchemical.com/chemical/fine-chemicals?grade=Technical"},
        {"name": "Potassium Iodide", "brand": "Spectrum Chemical", "link": "https://www.spectrumchemical.com/chemical/fine-chemicals?grade=Technical"}
    ],
    "Melting Point of Naphthalene": [
        {"name": "Naphthalene", "brand": "Spectrum Chemical", "link": "https://www.spectrumchemical.com/chemical/fine-chemicals?grade=Technical"}
    ]
}

# --- Helper Functions ---
def reset_experiment():
    st.session_state.score = 100
    st.session_state.step_index = 0
    st.session_state.page = 'dashboard'

def finish_experiment():
    # Save result to mock teacher data
    st.session_state.teacher_data.append({
        "name": st.session_state.student_name,
        "experiment": st.session_state.selected_experiment,
        "score": st.session_state.score
    })
    st.session_state.page = 'completion'

def next_step():
    steps = EXPERIMENTS[st.session_state.selected_experiment]
    if st.session_state.step_index < len(steps) - 1:
        st.session_state.step_index += 1
    else:
        finish_experiment()

def handle_warning(choice):
    if choice == "ignore":
        st.session_state.score -= 10
        st.toast("⚠️ Safety Warning Ignored! -10 Points", icon="🚨")
    else:
        st.toast("✅ Safety Protocol Followed", icon="🛡️")
    
    # Move to next step after handling warning
    next_step()

# --- Views ---

def show_dashboard():
    st.title("🧪 ChemSafe Virtual Lab")
    st.subheader("Student Dashboard")
    
    with st.form("login_form"):
        name = st.text_input("Student Name", value=st.session_state.student_name)
        student_class = st.text_input("Class/Grade", value=st.session_state.student_class)
        experiment = st.selectbox("Select Experiment", list(EXPERIMENTS.keys()))
        
        submitted = st.form_submit_button("Start Experiment")
        
        if submitted:
            if name and student_class:
                st.session_state.student_name = name
                st.session_state.student_class = student_class
                st.session_state.selected_experiment = experiment
                st.session_state.page = 'simulation'
                st.rerun()
            else:
                st.error("Please enter your name and class.")

def show_simulation():
    exp_name = st.session_state.selected_experiment
    steps = EXPERIMENTS[exp_name]
    current_step = steps[st.session_state.step_index]
    
    # Sidebar Info
    with st.sidebar:
        st.header(f"👤 {st.session_state.student_name}")
        st.write(f"Class: {st.session_state.student_class}")
        st.divider()
        st.metric("Safety Score", f"{st.session_state.score}/100")
        st.progress((st.session_state.step_index) / len(steps), text=f"Step {st.session_state.step_index + 1} of {len(steps)}")
        
        st.divider()
        st.subheader("📦 Chemical Info")
        if exp_name in CHEMICAL_METADATA:
            for chem in CHEMICAL_METADATA[exp_name]:
                with st.expander(f"ℹ️ {chem['name']}"):
                    st.write(f"**Brand:** {chem['brand']}")
                    st.markdown(f"[View Catalog]({chem['link']})")

    st.title(f"🔬 {exp_name}")
    
    # Step Display
    st.markdown(f"""
    <div style="text-align: center; padding: 20px; border: 2px solid #f0f2f6; border-radius: 10px; margin-bottom: 20px;">
        <div style="font-size: 80px;">{current_step['icon']}</div>
        <h2>Step {st.session_state.step_index + 1}</h2>
        <p style="font-size: 20px;">{current_step['instruction']}</p>
    </div>
    """, unsafe_allow_html=True)

    # Action Area
    if current_step['warning']:
        st.warning(f"⚠️ SAFETY ALERT: {current_step['warning']}")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✅ I understand the safety warning", use_container_width=True):
                handle_warning("understand")
                st.rerun()
        with col2:
            if st.button("❌ Ignore warning", use_container_width=True):
                handle_warning("ignore")
                st.rerun()
    else:
        if st.button("Next Step ➡️", use_container_width=True):
            next_step()
            st.rerun()

def show_completion():
    st.balloons()
    st.title("🎉 Experiment Completed!")
    
    score = st.session_state.score
    color = "green" if score >= 80 else "orange" if score >= 50 else "red"
    
    st.markdown(f"""
    <div style="text-align: center; padding: 30px;">
        <h2>Final Safety Score</h2>
        <h1 style="color: {color}; font-size: 60px;">{score}/100</h1>
    </div>
    """, unsafe_allow_html=True)
    
    if score == 100:
        st.success("Perfect! You are a safety expert. 🌟")
    elif score >= 80:
        st.info("Great job! Just be a bit more careful next time.")
    else:
        st.error("Please review safety protocols before the next lab.")

    st.divider()
    
    if st.button("🔄 Start New Experiment", use_container_width=True):
        reset_experiment()
        st.rerun()

def show_teacher_view():
    st.title("👨‍🏫 Teacher Preview")
    st.write("Live monitoring of student safety performance.")
    
    # Convert mock data to dataframe for display
    st.table(st.session_state.teacher_data)
    
    st.info("This is a prototype view. In the full version, this would update in real-time.")

# --- Main App Logic ---

# Sidebar Navigation for Demo Purpose
view_mode = st.sidebar.radio("View Mode", ["Student View", "Teacher View"])

if view_mode == "Teacher View":
    show_teacher_view()
else:
    if st.session_state.page == 'dashboard':
        show_dashboard()
    elif st.session_state.page == 'simulation':
        show_simulation()
    elif st.session_state.page == 'completion':
        show_completion()
