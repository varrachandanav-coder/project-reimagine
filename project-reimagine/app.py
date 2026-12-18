import streamlit as st
from backend import generate_redesign_plan

def main():
    st.title("Project Reimagine – Redesign Any Room Using AI")
    
    st.header("Upload Room Photograph")
    room_photo = st.file_uploader("Choose a photo...", type=["jpg", "jpeg", "png"])
    if room_photo is not None:
        st.image(room_photo, caption="Uploaded Photo", use_container_width=True)
    st.header("Design Preferences")
    
    budget = st.number_input("Budget Range ($)", min_value=0, step=10)
    design_theme = st.selectbox("Select Design Theme", ["Modern", "Classic", "Futuristic", "Minimalist"])
    
    if st.button("Generate Redesign Plan"):
        if room_photo is None:
            st.warning("Please upload a room photo first.")
        else:
            with st.spinner("Generating your redesign plan..."):
                redesign_plan = generate_redesign_plan(room_photo, budget, design_theme)
                st.write(redesign_plan)

if __name__ == "__main__":
    main()