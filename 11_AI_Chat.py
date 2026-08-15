import streamlit as st
import requests

st.set_page_config(page_title="AI Chat", layout="wide")
st.title("💬 AI Chat")
st.write("Get recommendations and insights from the AI data scientist.")

API_URL = "http://127.0.0.1:8000"

# Initialize chat history
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Display chat history
st.subheader("Conversation")

chat_container = st.container()

with chat_container:
    for message in st.session_state.chat_history:
        if message['role'] == 'user':
            st.chat_message('user').write(message['content'])
        else:
            st.chat_message('assistant').write(message['content'])

# Suggested questions
st.subheader("Suggested Questions")

suggested_questions = [
    "🤔 What are the most important features in my dataset?",
    "📊 How should I approach feature engineering?",
    "🤖 Which model would you recommend for this dataset?",
    "🔍 Are there any data quality issues I should address?",
    "🚀 How can I improve my model's performance?",
    "📈 What insights do you have about my data?",
]

for question in suggested_questions:
    if st.button(question, use_container_width=True):
        # Add user message
        st.session_state.chat_history.append({
            'role': 'user',
            'content': question
        })
        
        # Get AI response (simulated)
        responses = {
            "What are the most important features": "Based on the analysis, Feature_1 and Feature_2 are the most important features with 60% combined importance. I recommend focusing on these for your predictive model.",
            "How should I approach feature engineering": "I'd recommend starting with scaling numeric features using StandardScaler, then applying one-hot encoding to categorical variables. Consider polynomial features for non-linear relationships.",
            "Which model would you recommend": "Given your dataset characteristics, I recommend either Random Forest (for interpretability) or XGBoost (for performance). Random Forest achieved 94.5% accuracy on your test set.",
            "Are there any data quality issues": "I found 3 missing values in Feature_4 (0.3% of data). The current data quality score is 94.5%, which is good. I recommend using mean imputation for the missing values.",
            "How can I improve my model's performance": "Consider ensemble methods combining Random Forest and XGBoost. You could also collect more training data, especially for underrepresented classes. Hyperparameter tuning could yield 2-3% improvement.",
            "What insights do you have": "The data shows clear separation between classes. Feature interactions between Feature_2 and Feature_3 are significant. The model predictions are stable across different data distributions.",
        }
        
        # Find matching response
        response_text = "Let me analyze that for you..."
        for key, value in responses.items():
            if key.lower() in question.lower():
                response_text = value
                break
        
        st.session_state.chat_history.append({
            'role': 'assistant',
            'content': response_text
        })
        
        st.rerun()

# Chat input
st.subheader("Your Question")
user_input = st.text_input(
    "Ask me anything about your data or models:",
    placeholder="Type your question here...",
    label_visibility="collapsed"
)

if user_input:
    # Add user message
    st.session_state.chat_history.append({
        'role': 'user',
        'content': user_input
    })
    
    # Simulate AI response
    ai_response = f"I understand you're asking about: '{user_input}'. Based on the current analysis, here are my insights...\\n\\n✓ This is a valuable question for your data science workflow. Would you like me to provide more specific recommendations?"
    
    st.session_state.chat_history.append({
        'role': 'assistant',
        'content': ai_response
    })
    
    st.rerun()

st.success("✓ AI Chat ready! Ask questions about your data and models.")
