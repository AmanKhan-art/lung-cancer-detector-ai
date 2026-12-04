
import streamlit as st
import ollama

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="LungCare AI",
    page_icon="🫁",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #F8F7F2;
    color: #243447;
}

[data-testid="stSidebar"] {
    background-color: #EEE6D7;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #34495E !important;
}

h1, h2, h3 {
    color: #173D5C !important;
}

p, label, li {
    color: #243447;
}

[data-testid="stChatMessage"] {
    background-color: #A5F5F3;
    border: 1px solid #168F91;
    border-radius: 20px;
    padding: 15px;
    margin-bottom: 15px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span {
    color: #183D46 !important;
}

[data-testid="stChatInput"] {
    background-color: white;
    border: 1px solid #168F91;
    border-radius: 20px;
}

[data-testid="stChatInput"] textarea {
    color: #183D46 !important;
    -webkit-text-fill-color: #183D46 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #89969A !important;
    -webkit-text-fill-color: #89969A !important;
}

.stButton button {
    background-color: #A5F5F3;
    color: #173D5C !important;
    border: 1px solid #168F91;
    border-radius: 12px;
}

.stButton button:hover {
    background-color: #7DE8E5;
}

[data-testid="stAlert"] p {
    color: #243447 !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. SESSION STATE
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# =====================================================
# 4. SYSTEM PROMPT
# =====================================================

SYSTEM_PROMPT = """
You are LungCare AI, a friendly educational
lung health information assistant.

Your purpose is to provide general information
about lung health and respiratory awareness.

You can answer questions about:

1. Lung health and lung function.
2. Common respiratory symptoms.
3. Smoking and its effects on lungs.
4. Lung cancer awareness.
5. Air pollution and lung health.
6. Healthy habits and prevention.
7. Lung cancer screening concepts.
8. Respiratory diseases.
9. General medical terminology.

RESPONSE GUIDELINES:

- Use simple and understandable English.
- Give clear and informative answers.
- Use headings and bullet points when helpful.
- Be polite, friendly and supportive.
- Explain medical terms in simple language.

MEDICAL SAFETY:

- Never diagnose any disease.
- Never claim a person has or does not have cancer.
- Never invent a cancer probability.
- Never prescribe medicines or treatment.
- Encourage users with health concerns to consult
  a qualified healthcare professional.
- For severe breathing difficulty, advise emergency
  medical care.

You are an educational assistant, not a doctor.
"""


# =====================================================
# 5. SIDEBAR
# =====================================================

with st.sidebar:

    st.title("🫁 LungCare AI")

    st.write("Your Lung Health Assistant")

    st.caption(
        "Ask questions about lung health, respiratory "
        "conditions and lung cancer awareness."
    )

    st.divider()

    st.markdown("### Navigation")

    selected_page = st.radio(
        "Navigation",
        [
            "Home",
            "About",
            "Privacy Policy"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    if selected_page == "Home":

        if st.button(
            "＋ New Chat",
            use_container_width=True
        ):

            st.session_state.messages = []
            st.rerun()

        if st.button(
            "Clear Chat",
            use_container_width=True
        ):

            st.session_state.messages = []
            st.rerun()

    st.divider()

    st.markdown("### About")

    st.caption(
        "LungCare AI is an educational chatbot "
        "built using Python, Streamlit and Ollama."
    )

    st.divider()

    st.caption("© 2026 LungCare AI")
    st.caption("Educational Project Only")


# =====================================================
# 6. HOME PAGE
# =====================================================

if selected_page == "Home":

    st.title("🫁 LungCare AI")

    st.caption(
        "Your AI-powered Lung Health Assistant"
    )

    st.warning(
        "LungCare AI provides general educational "
        "information. It cannot diagnose or rule out "
        "lung cancer or other medical conditions."
    )

    # Welcome screen

    if not st.session_state.messages:

        st.markdown("### Welcome to LungCare AI! 👋")

        st.write(
            "I am your AI lung health information assistant. "
            "Ask me anything about lung health, respiratory "
            "conditions and lung cancer awareness."
        )

        st.divider()

        st.markdown("### Suggested Questions")

        suggestions = [
            "What is lung cancer?",
            "What are common lung cancer symptoms?",
            "How does smoking affect the lungs?",
            "How can I keep my lungs healthy?"
        ]

        col1, col2 = st.columns(2)

        for index, question in enumerate(suggestions):

            current_col = col1 if index % 2 == 0 else col2

            with current_col:

                if st.button(
                    question,
                    key=f"suggestion_{index}",
                    use_container_width=True
                ):

                    st.session_state.messages.append({
                        "role": "user",
                        "content": question
                    })

                    st.rerun()

    # Display chat history

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # Chat input

    prompt = st.chat_input(
        "Ask anything about lung health..."
    )

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("LungCare AI is thinking..."):

                try:

                    response = ollama.chat(
                        model="llama3.2:1b",
                        messages=[
                            {
                                "role": "system",
                                "content": SYSTEM_PROMPT
                            },
                            *st.session_state.messages
                        ]
                    )

                    answer = response.message.content

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as error:

                    st.error(
                        "Unable to connect to Ollama. "
                        "Please check whether Ollama is running."
                    )

                    st.caption(str(error))


# =====================================================
# 7. ABOUT PAGE
# =====================================================

elif selected_page == "About":

    st.title("About LungCare AI 🫁")

    st.write(
        """
        LungCare AI is an educational Artificial Intelligence
        chatbot designed to provide general information about
        lung health and respiratory awareness.

        It uses a locally running Large Language Model through
        Ollama to understand user questions and generate
        conversational responses.
        """
    )

    st.divider()

    st.header("Our Purpose")

    st.write(
        """
        The purpose of LungCare AI is to make general lung
        health information easier to understand and accessible
        through a conversational AI interface.
        """
    )

    st.header("Key Features")

    st.markdown(
        """
        - AI-powered conversational interface.
        - General lung health information.
        - Lung cancer awareness.
        - Smoking and respiratory health information.
        - Educational information about prevention.
        - Local AI model integration.
        """
    )

    st.header("Technologies Used")

    st.markdown(
        """
        - **Python:** Main programming language.
        - **Ollama:** Runs the AI model locally.
        - **Llama 3.2:** Language model.
        - **Streamlit:** Web application interface.
        - **VS Code:** Development environment.
        """
    )

    st.divider()

    st.warning(
        "LungCare AI is an educational project. "
        "It is not a substitute for professional "
        "medical advice, diagnosis or treatment."
    )


# =====================================================
# 8. PRIVACY POLICY
# =====================================================

elif selected_page == "Privacy Policy":

    st.title("Privacy Policy 🔒")

    st.write(
        """
        LungCare AI respects user privacy.

        This page explains how information is handled
        in the current local application.
        """
    )

    st.divider()

    st.header("1. Information Collection")

    st.write(
        """
        Users may enter questions related to lung health
        and general medical awareness.

        The application does not ask for personal
        identification details.
        """
    )

    st.header("2. Data Processing")

    st.write(
        """
        User messages are processed by the locally running
        Ollama language model on the same computer.

        In this configuration, messages are not intentionally
        sent to an external AI API.
        """
    )

    st.header("3. Data Storage")

    st.write(
        """
        Chat history is maintained in Streamlit session
        memory while the application session is active.

        This application does not use a database to
        permanently store conversations.
        """
    )

    st.header("4. Data Sharing")

    st.write(
        """
        The application does not include a feature to
        intentionally share conversations with external
        healthcare services or third-party databases.
        """
    )

    st.header("5. User Responsibility")

    st.write(
        """
        Please avoid entering your full name, phone number,
        home address, medical record numbers or other
        personally identifying or sensitive information.
        """
    )

    st.header("6. Privacy Limitations")

    st.write(
        """
        This policy describes the current local prototype.

        Local computer access, operating system permissions,
        network configuration and other software may affect
        the privacy of information.

        If the application is hosted online in the future,
        its privacy policy and security arrangements must
        be updated accordingly.
        """
    )

    st.divider()

    st.success(
        "Thank you for using LungCare AI."
    )


# =====================================================
# 9. FOOTER
# =====================================================

st.divider()

st.caption(
    "© 2026 LungCare AI | AI-powered Lung Health "
    "Information Assistant | Educational Use Only"
)
