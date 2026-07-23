import streamlit as st


def show_battle_log(logs):

    st.subheader("Battle Log")

    if len(logs) == 0:
        st.info("No battle events.")
        return

    for log in logs:

        if log.startswith("[SUCCESS]"):
            st.success(log.replace("[SUCCESS]", "").strip(), icon=None)
        elif log.startswith("[FAILED]"):
            st.error(log.replace("[FAILED]", "").strip(), icon=None)
        else:
            st.write(log)
