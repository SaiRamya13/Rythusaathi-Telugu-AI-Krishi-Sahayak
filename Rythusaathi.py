import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

# ============================================================
# SESSION STATE - IDI FIRST LO NE UNDALI
# ============================================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "lang" not in st.session_state:
    st.session_state.lang = "en"

# ============================================================
# HOME PAGE
# ============================================================
def home_page():

    lang = st.session_state.lang

    # ---------------- TITLE ----------------
    st.markdown("""
        <h1 style="text-align:center; color:#2E8B57; font-size:48px; margin-bottom:5px;">
        AICW
        </h1>
        """, unsafe_allow_html=True
    )

    st.markdown("""
        <h2 style="text-align:center; color:#333; margin-top:0px;">
        Artificial Intelligence Career for Women
        </h2>
        """, unsafe_allow_html=True
    )

    st.markdown("""
        <h3 style="text-align:center; color:#2E8B57;">
        🌱 RYTHUSAATHI - రైతుసాథి 🌱
        </h3>
        """, unsafe_allow_html=True
    )
    st.markdown("---")

    # ---------------- LANGUAGE ----------------
    col1, col2, col3 = st.columns([4, 1.2, 1.2])
    with col2:
        if st.button("English", use_container_width=True):
            st.session_state.lang = "en"
            st.rerun()
    with col3:
        if st.button("తెలుగు", use_container_width=True):
            st.session_state.lang = "te"
            st.rerun()
    st.markdown("---")

    # ---------------- AICW DETAILS ----------------
    if lang == "en":
        st.markdown("## 👩‍💻 AICW – Artificial Intelligence Career for Women")
        st.write("**AICW (Artificial Intelligence Career for Women)** is a program designed to empower women with Artificial Intelligence skills and prepare them for future technology careers.")
        st.write("The program encourages students to learn Artificial Intelligence, Machine Learning and emerging technologies while developing solutions for real-world problems.")
        st.write("As part of this program, our team developed **RYTHUSAATHI – Telugu AI Krishi Sahayak**, an AI-based agriculture assistance system for farmers.")
    else:
        st.markdown("## 👩‍💻 AICW – మహిళల కోసం కృత్రిమ మేధస్సు వృత్తి")
        st.write("**AICW (Artificial Intelligence Career for Women)** అనేది మహిళలకు కృత్రిమ మేధస్సు నైపుణ్యాలను అందించి, భవిష్యత్ సాంకేతిక వృత్తులకు సిద్ధం చేయడానికి రూపొందించిన కార్యక్రమం.")
        st.write("ఈ కార్యక్రమం ద్వారా విద్యార్థులు Artificial Intelligence, Machine Learning మరియు ఆధునిక సాంకేతికతలను నేర్చుకుని, వాస్తవ ప్రపంచ సమస్యలకు పరిష్కారాలను రూపొందించడానికి ప్రోత్సహించబడతారు.")
        st.write("ఈ కార్యక్రమంలో భాగంగా మా బృందం రైతులకు సహాయపడే **RYTHUSAATHI – Telugu AI Krishi Sahayak** అనే AI ఆధారిత వ్యవసాయ సహాయక వ్యవస్థను రూపొందించింది.")
    st.markdown("---")

    # ---------------- TEAM + PROJECT ----------------
    left_col, right_col = st.columns([1, 1], gap="large")

    # LEFT - TEAM + GUIDE
    with left_col:
        if lang == "en":
            st.markdown("## 👩‍💻 Our Team")
            st.write("**Team Lead:** G. Sai Ramya")
            st.write("**Team Member 1:** T. Sowmya Priya")
            st.write("**Team Member 2:** S. Chinni Venkata Lakshmi")
            st.write("**Team Member 3:** I. Swathi Prasanna")
            st.write("**Department: CSE**") 
            st.write("**Branch: IT**")  
            st.write("**College: VSM College of Engineering**")
            st.markdown("---")
            st.markdown("## 🧭 Project Guide")
            st.write("**Mr. Abdul Aziz Md**")
            st.write("Co-lead, Corporate Trainer")
            st.markdown("---")
            st.markdown("**Special Thanks**")
            st.write("With the guidance of our mentor Mr. Abdul Aziz Md sir, we were able to complete this project successfully. Your support, suggestions, and training helped us build RYTHUSAATHI. Thank you so much Sir 🙏")
        else:
            st.markdown("## 👩‍💻 మా బృందం")
            st.write("**టీమ్ లీడ్:** G. సాయి రమ్య")
            st.write("**బృంద సభ్యుడు 1:** T. సౌమ్య ప్రియ")
            st.write("**బృంద సభ్యుడు 2:** S. చిన్ని వెంకట లక్ష్మి")
            st.write("**బృంద సభ్యుడు 3:** I. స్వాతి ప్రసన్న")
            st.write("**విభాగం: CSE**")
            st.write("**శాఖ: IT**")
            st.write("**కళాశాల: VSM College of Engineering**")
            st.markdown("---")
            st.markdown("## 🧭 ప్రాజెక్ట్ గైడ్")
            st.write("**Mr. అబ్దుల్ అజీజ్ Md**")
            st.write("కో-లీడ్, కార్పొరేట్ ట్రైనర్")
            st.markdown("---")
            st.markdown("**ప్రత్యేక ధన్యవాదాలు**")
            st.write("""మా మార్గదర్శి Mr. అబ్దుల్ అజీజ్ Md సార్ మార్గదర్శకత్వం వల్లనే ఈ ప్రాజెక్ట్‌ను మేము విజయవంతంగా పూర్తి చేయగలిగాము. మీ మద్దతు, సూచనలు మరియు శిక్షణతోనే మేము RYTHUSAATHI ని రూపొందించాము. ధన్యవాదాలు సార్ 🙏""")

    # RIGHT - PROJECT DESCRIPTION
    with right_col:
        if lang == "en":
            st.markdown("## 🌱 RYTHUSAATHI – Telugu AI Krishi Sahayak")
            st.markdown("### 📌 Project Description")
            st.write("RYTHUSAATHI is an AI-based agriculture assistance system developed to help farmers identify crop leaf diseases using an uploaded leaf image.")
            st.write("The system analyzes the uploaded image using a trained Artificial Intelligence model and predicts whether the leaf is healthy or affected by a particular disease.")
            st.markdown("### 🌾 Problem Statement")
            st.write("Farmers may face difficulty in identifying crop diseases at an early stage. Limited access to agricultural experts, time constraints and language barriers can make disease identification difficult.")
            st.markdown("### 💡 Our Solution")
            st.write("RYTHUSAATHI provides a simple platform where farmers can upload a crop leaf image and receive an AI-based disease prediction.")
            st.write("The system provides the predicted disease, confidence score, treatment guidance and prevention information in English and Telugu.")
            st.markdown("### 🚜 Key Features")
            st.write("🌿 Crop Leaf Disease Detection\n\n🔍 AI-Based Disease Prediction\n\n📊 Confidence Score\n💊 Treatment Guidance\n\n🛡️ Prevention Suggestions\n🗣️ English and Telugu Support\n\n🤖 AI Farmer Assistant")
            st.markdown("### 🎯 Project Objective")
            st.write("The main objective of RYTHUSAATHI is to make AI-based agricultural assistance simple, accessible and useful for farmers.")
            st.info("🌱 **Our Mission:** Make AI-based agricultural assistance simple and accessible for every farmer.")
        else:
            st.markdown("## 🌱 RYTHUSAATHI – తెలుగు AI కృషి సహాయకుడు")
            st.markdown("### 📌 ప్రాజెక్ట్ వివరణ")
            st.write("RYTHUSAATHI అనేది రైతులకు పంట ఆకుల వ్యాధులను గుర్తించడంలో సహాయపడే AI ఆధారిత వ్యవసాయ సహాయక వ్యవస్థ.")
            st.write("రైతులు ఆకు చిత్రాన్ని అప్లోడ్ చేసినప్పుడు, శిక్షణ పొందిన Artificial Intelligence మోడల్ ఆ చిత్రాన్ని విశ్లేషించి ఆకు ఆరోగ్యంగా ఉందా లేదా ఏదైనా వ్యాధి ఉందా అని గుర్తిస్తుంది.")
            st.markdown("### 🌾 సమస్య")
            st.write("పంట వ్యాధులను ప్రారంభ దశలో గుర్తించడం రైతులకు కొన్నిసార్లు కష్టంగా ఉంటుంది. వ్యవసాయ నిపుణుల అందుబాటు, సమయం మరియు భాషా సమస్యలు కూడా రైతులకు ఇబ్బందులు కలిగించవచ్చు.")
            st.markdown("### 💡 మా పరిష్కారం")
            st.write("RYTHUSAATHI ద్వారా రైతులు తమ పంట ఆకు చిత్రాన్ని సులభంగా అప్లోడ్ చేసి AI ఆధారిత వ్యాధి గుర్తింపును పొందవచ్చు.")
            st.write("ఈ సిస్టమ్ గుర్తించిన వ్యాధి పేరు, Confidence Score, చికిత్స సూచనలు మరియు నివారణ సమాచారాన్ని ఇంగ్లీష్ మరియు తెలుగులో అందిస్తుంది.")
            st.markdown("### 🚜 ముఖ్యమైన ఫీచర్లు")
            st.write("🌿 పంట ఆకు వ్యాధి గుర్తింపు\n🔍 AI ఆధారిత వ్యాధి అంచనా\n\n📊 ఖచ్చితత్వ శాతం\n\n💊 చికిత్స సూచనలు\n\n🛡️ నివారణ సూచనలు\n🗣️ ఇంగ్లీష్ మరియు తెలుగు సపోర్ట్\n🤖 AI రైతు సహాయకుడు")
            st.markdown("### 🎯 ప్రాజెక్ట్ లక్ష్యం")
            st.write("AI ఆధారిత వ్యవసాయ సహాయాన్ని రైతులకు సులభంగా, అందుబాటులో మరియు ఉపయోగకరంగా అందించడం RYTHUSAATHI ప్రాజెక్ట్ యొక్క ప్రధాన లక్ష్యం.")
            st.info("🌱 **మా లక్ష్యం:** AI ఆధారిత వ్యవసాయ సహాయాన్ని ప్రతి రైతుకు సులభంగా అందుబాటులోకి తీసుకురావడం.")

    # ---------------- START PROJECT ----------------
    st.markdown("---")
    if lang == "en":
        button_text = "🚀 Start Project Demo"
    else:
        button_text = "🚀 ప్రాజెక్ట్ డెమో ప్రారంభించు"
    
    b1, b2, b3 = st.columns([2, 1.5, 2])
    with b2:
        if st.button(button_text, use_container_width=True, type="primary"):
            st.session_state.page = "main"
            st.rerun()
# ============================================================
# PROJECT PAGE
# ============================================================
def project_page():

    # ---------------- BACK BUTTON ----------------
    if st.button("← Back to Home"):
        st.session_state.page = "home"
        st.rerun()
    st.markdown("---")
    # ---------------- BACK BUTTON END ----------------

    # ================= MODEL =================
    
    @st.cache_resource
    def load_model():
    

        model = tf.keras.models.load_model(
            "rythusaathi_model.h5"
        )

        return model


    model = load_model()


    # ========================================================
    # OLLAMA
    # ========================================================

    llm = OllamaLLM(
        model="qwen2.5:7b"
    )


    # ========================================================
    # CLASS NAMES
    # ========================================================

    class_names = [
        'Apple___Apple_scab',
        'Apple___Black_rot',
        'Apple___Cedar_apple_rust',
        'Apple___healthy',
        'Blueberry___healthy',
        'Cherry___Powdery_mildew',
        'Cherry___healthy',
        'Corn___Cercospora_leaf_spot Gray_leaf_spot',
        'Corn___Common_rust',
        'Corn___Northern_Leaf_Blight',
        'Corn___healthy',
        'Grape___Black_rot',
        'Grape___Esca(Black_Measles)',
        'Grape___Leaf_blight(Isariopsis_Leaf_Spot)',
        'Grape___healthy',
        'Orange___Haunglongbing(Citrus_greening)',
        'Peach___Bacterial_spot',
        'Peach___healthy',
        'Pepper___Bacterial_spot',
        'Pepper___healthy',
        'Potato___Early_blight',
        'Potato___Late_blight',
        'Potato___healthy',
        'Raspberry___healthy',
        'Soybean___healthy',
        'Squash___Powdery_mildew',
        'Strawberry___Leaf_scorch',
        'Strawberry___healthy',
        'Tomato___Bacterial_spot',
        'Tomato___Early_blight',
        'Tomato___Late_blight',
        'Tomato___Leaf_Mold',
        'Tomato___Septoria_leaf_spot',
        'Tomato___Spider_mites Two-spotted_spider_mite',
        'Tomato___Target_Spot',
        'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
        'Tomato___Tomato_mosaic_virus',
        'Tomato___healthy'
    ]


    # ========================================================
    # TELUGU NAMES
    # ========================================================

    telugu_names = {
        'Apple_scab': 'ఆపిల్ స్కాబ్ వ్యాధి',
        'Black_rot': 'బ్లాక్ రాట్ వ్యాధి',
        'Cedar_apple_rust': 'సీడార్ ఆపిల్ రస్ట్',
        'Powdery_mildew': 'బూజు తెగులు',
        'Common_rust': 'సాధారణ తుప్పు వ్యాధి',
        'Late_blight': 'లేట్ బ్లైట్ వ్యాధి',
        'Early_blight': 'ఎర్లీ బ్లైట్ వ్యాధి',
        'Bacterial_spot': 'బాక్టీరియల్ స్పాట్ వ్యాధి',
        'healthy': 'ఆరోగ్యంగా ఉంది'
    }


    # ========================================================
    # KEEP YOUR EXISTING solutions DICTIONARY HERE
    # ========================================================

    solutions = {
        # ⬇️
        # NEE EXISTING COMPLETE solutions DICTIONARY
        # APPLE, CORN, GRAPE, ORANGE, PEACH,
        # PEPPER, POTATO, RASPBERRY, SOYBEAN,
        # SQUASH, STRAWBERRY, TOMATO...
        #
        # NEE CURRENT CODE LO UNNA DICTIONARY NI
        # EXACT GA IKKADE PASTE CHEYYALI.
    }


    # ========================================================
    # KEEP YOUR EXISTING prevention DICTIONARY HERE
    # ========================================================

    prevention = {
        # NEE EXISTING prevention dictionary
    }


    # ========================================================
    # KEEP YOUR EXISTING natural_care DICTIONARY HERE
    # ========================================================

    natural_care = {
        # NEE EXISTING natural_care dictionary
    }


    # ========================================================
    # UPLOAD IMAGE
    # ========================================================

    uploaded_file = st.file_uploader(
        "📷 ఆకు చిత్రాన్ని ఎంచుకోండి / Upload Leaf Image",
        type=["jpg", "jpeg", "png"]
    )


    if uploaded_file is not None:

        image = Image.open(
            uploaded_file
        ).convert("RGB")

        st.image(
            image,
            caption="అప్లోడ్ చేసిన చిత్రం",
            use_container_width=True
        )


        img = image.resize(
            (224, 224)
        )

        img_array = np.array(img) / 255.0

        img_array = np.expand_dims(
            img_array,
            axis=0
        )


        # ====================================================
        # PREDICTION
        # ====================================================

        if st.button(
            "Prediction / 🔍 వ్యాధిని పరీక్షించండి / Check Disease"
        ):

            with st.spinner(
                "విశ్లేషిస్తున్నాము..."
            ):

                prediction = model.predict(
                    img_array,
                    verbose=0
                )

                predicted_class = class_names[
                    np.argmax(prediction)
                ]

                confidence = float(
                    np.max(prediction) * 100
                )


                crop, disease_key = predicted_class.split(
                    "___"
                )

                disease_clean = disease_key.replace(
                    "_",
                    " "
                )

                telugu_disease = telugu_names.get(
                    disease_key,
                    disease_clean
                )


                if "healthy" in disease_key.lower():

                    status = "HEALTHY"

                    color = "green"

                    telugu_status = (
                        "ఈ ఆకు ఆరోగ్యంగా ఉంది"
                    )

                    english_status = (
                        "This leaf is HEALTHY"
                    )

                else:

                    status = "DISEASE DETECTED"

                    color = "red"

                    telugu_status = (
                        f"ఈ ఆకు {telugu_disease} సోకింది"
                    )

                    english_status = (
                        f"This leaf has {disease_clean}"
                    )


                st.session_state["prediction_data"] = {

                    "predicted_class": predicted_class,

                    "crop": crop,

                    "disease_key": disease_key,

                    "disease_clean": disease_clean,

                    "telugu_disease": telugu_disease,

                    "confidence": confidence,

                    "status": status,

                    "color": color,

                    "telugu_status": telugu_status,

                    "english_status": english_status,
                }


        # ====================================================
        # RESULT
        # ====================================================

        if "prediction_data" in st.session_state:

            data = st.session_state["prediction_data"]


            st.markdown(
                f"""
                <h2 style="
                    color:{data['color']};
                    text-align:center;
                    font-size:35px;
                ">
                Result: {data['status']}
                </h2>
                """,
                unsafe_allow_html=True
            )


            st.write(
                f"**Crop / పంట:** {data['crop']}"
            )

            st.write(
                f"**Disease / వ్యాధి:** "
                f"{data['disease_clean']} | "
                f"{data['telugu_disease']}"
            )

            st.write(
                f"**Confidence / ఖచ్చితత్వం:** "
                f"{data['confidence']:.2f}%"
            )


            st.success(
                f"**English:** "
                f"{data['english_status']}"
            )

            st.success(
                f"**తెలుగు:** "
                f"{data['telugu_status']}"
            )


            # =================================================
            # TREATMENT
            # =================================================

            st.subheader(
                "💊 Treatment / చికిత్స"
            )


            sol = solutions.get(
                data["predicted_class"],
                {
                    "en":
                    "No specific treatment information available. "
                    "Please consult a local agriculture officer.",

                    "te":
                    "ఈ వ్యాధికి ప్రత్యేకమైన చికిత్స సమాచారం "
                    "అందుబాటులో లేదు. స్థానిక వ్యవసాయ అధికారిని "
                    "సంప్రదించండి."
                }
            )


            st.info(
                f"**English:**\n{sol['en']}"
            )

            st.info(
                f"**తెలుగు:**\n{sol['te']}"
            )


            # =================================================
            # GENERATIVE AI
            # =================================================

            st.divider()

            st.subheader(
                "🤖 AI Farmer Assistant / AI రైతు సహాయకుడు"
            )


            if st.button(
                "🤖 Get AI Farmer Advice / AI సలహా పొందండి"
            ):

                ai_input = f"""
You are RythuSaathi, an agricultural AI assistant for farmers.

Crop: {data["crop"]}
Detected Disease: {data["disease_clean"]}
Confidence: {data["confidence"]:.2f}%

Give a SHORT, CLEAR and SAFE answer about the detected disease.

Rules:
- Give BOTH English and Telugu.
- Telugu must be natural, simple Telugu for an Indian farmer.
- Do not use Hindi or other languages.
- Do not produce random or meaningless words.
- Do not translate word-by-word.
- Do not invent facts.
- Do not give pesticide doses or quantities.
- For chemical treatment, tell the farmer to follow the product label.
- Suggest a local agriculture expert for severe cases.

Use EXACTLY this structure:

ENGLISH

Disease Explanation:
<simple explanation>

Treatment:
<safe practical treatment>

Prevention:
<simple prevention steps>

Natural / Organic Care:
<safe natural care>

TELUGU

వ్యాధి వివరణ:
<సులభమైన సహజ తెలుగు వివరణ>

చికిత్స:
<సురక్షితమైన ఆచరణాత్మక చికిత్స>

నివారణ:
<సులభమైన నివారణ చర్యలు>

సహజ / సేంద్రీయ సంరక్షణ:
<సురక్షితమైన సహజ సంరక్షణ>

Return only this structure.
"""


                with st.spinner(
                    "🤖 AI రైతు సలహా తయారు చేస్తోంది..."
                ):

                    try:

                        st.success(
                            "🤖 AI Farmer Advice"
                        )

                        st.write_stream(
                            llm.stream(ai_input)
                        )

                    except Exception as e:

                        st.error(
                            "AI response రావడంలో సమస్య వచ్చింది. "
                            "Ollama మరియు qwen2.5:7b model running "
                            "లో ఉన్నాయో check చేయండి."
                        )

                        st.code(str(e))


# ============================================================
# FINAL PAGE ROUTING — ONLY ONCE
# ============================================================

if st.session_state.page == "home":
    home_page()
elif st.session_state.page == "main":
    project_page()