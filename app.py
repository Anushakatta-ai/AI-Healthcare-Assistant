import streamlit as st

st.title("🏥 AI Healthcare Assistant")

symptoms = st.text_area("Describe your symptoms")

if st.button("Analyze"):
    text = symptoms.lower()

    st.success("Analysis Complete")

    st.warning("This is not a medical diagnosis. Please consult a doctor for serious symptoms.")

    if "fever" in text and "cough" in text:
        st.write("Possible causes: Common cold, flu, COVID-19, throat infection, or seasonal infection.")
        st.write("General advice: Rest, drink fluids, monitor temperature, and avoid close contact with others.")
        st.write("Seek medical help if fever is high, symptoms last more than 3 days, breathing is difficult, or chest pain occurs.")

    elif "headache" in text:
        st.write("Possible causes: Stress, dehydration, migraine, lack of sleep, or eye strain.")
        st.write("General advice: Drink water, rest in a quiet room, and reduce screen time.")
        st.write("Seek medical help if headache is severe, sudden, or comes with vomiting or vision problems.")

    elif "stomach" in text or "vomit" in text:
        st.write("Possible causes: Food poisoning, indigestion, stomach infection, or dehydration.")
        st.write("General advice: Drink fluids, eat light food, and rest.")
        st.write("Seek medical help if vomiting continues, there is blood, or severe stomach pain occurs.")

    else:
        st.write("Possible causes: Symptoms may be due to common illness, stress, infection, or lifestyle factors.")
        st.write("General advice: Rest, stay hydrated, and monitor your symptoms.")
        st.write("Seek medical help if symptoms worsen or continue for several days.")