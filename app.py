
import streamlit as st

from assistant import generate_response, MODEL
from guardrails import check_guardrails, check_output_guardrails
from cost_tracker import track_usage


st.set_page_config(
    page_title="AptiMentor AI",
    page_icon="🎓",
    layout="wide"
)

# Initialize session
if "messages" not in st.session_state:
    st.session_state.messages = []

if "usage" not in st.session_state:
    st.session_state.usage = []


# Sidebar
st.sidebar.title("🎓 AptiMentor AI")

st.sidebar.write(
    "Your AI-powered aptitude and interview assistant."
)

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.session_state.usage = []
    st.rerun()


# Main heading
st.title("🎓 AptiMentor AI")
st.caption("A Grounded Aptitude & Interview Preparation Assistant")

st.divider()


# Dashboard metrics
total_tokens = sum(
    item["total_tokens"] for item in st.session_state.usage
)

total_cost = sum(
    item["estimated_total_cost_usd"]
    for item in st.session_state.usage
)

col1, col2, col3 = st.columns(3)

col1.metric("API Requests", len(st.session_state.usage))
col2.metric("Total Tokens", total_tokens)
col3.metric("Estimated Cost (USD)", f"${total_cost:.6f}")

st.divider()


# Display conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
question = st.chat_input("Ask your aptitude question...")


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    allowed, message = check_guardrails(question)

    with st.chat_message("assistant"):

        if not allowed:

            st.warning("Guardrail blocked this question.")
            st.write(message)

            answer = message

        else:

            try:

                with st.spinner("AptiMentor is thinking..."):

                    response = generate_response(question)
                    generated_answer = response.text or ""

                    output_allowed, output_message = (
                        check_output_guardrails(generated_answer)
                    )

                    if output_allowed:
                        answer = generated_answer
                        st.markdown(answer)
                    else:
                        answer = output_message
                        st.warning(output_message)

                    if response.usage_metadata:

                        usage = track_usage(
                            response.usage_metadata,
                            MODEL
                        )

                        st.session_state.usage.append(usage)

            except Exception as e:

                answer = "Sorry, something went wrong."
                st.error(str(e))

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


# Usage details
st.divider()

with st.expander("📊 API Usage Details"):

    st.write("Model:", MODEL)
    st.write("Total API requests:", len(st.session_state.usage))
    st.write("Total tokens:", total_tokens)

    st.write(
        "Estimated paid-tier cost: $",
        round(total_cost, 8)
    )

    st.caption(
        "Estimated cost uses configured pricing and is not "
        "a statement of actual billing."
    )
