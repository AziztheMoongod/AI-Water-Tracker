import streamlit as st
import pandas as pd 
from agent import WaterIntakeAgent
from database import log_intake,get_intake_history

agent = WaterIntakeAgent()

#session state to track start 

if "tracker_started" not in st.session_state:
    st.session_state.tracker_started = False

#welcome session   
if not st.session_state.tracker_started:
    st.title("welcome to AI water Tracker")
    st.markdown(
        "Track your daily hydration with AI assistant."
        "Log your intake and get smart Feedback!")

    if st.button("start Tracking"):
        st.session_state.tracker_started=True
        st.rerun()
else:
  st.title("AI water Tracker Dashboard")
  user_id= st.text_input("Enter User ID")
  intake_ml= st.number_input("Enter intake(ml)",min_value=0)
  if st.button("submit"):
      feedback = agent.analyse_intake(intake_ml)
      log_intake(user_id,intake_ml)
      st.success(f"logged{intake_ml}ml for {user_id}")
      st.info(feedback)
    
  if user_id:
      history=get_intake_history(user_id)
      if history:
          df=pd.DataFrame(history,columns=["intake(ml)","Date"])
          st.subheader("intake History")
          st.subheader("intake History")
          st.dataframe(df)
          st.line_chart(df.set_index("Date"))

