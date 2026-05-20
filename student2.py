# Student Result Manager Website with UI (Streamlit)
import streamlit as st

# Dictionary to store student data
if 'students' not in st.session_state:
    st.session_state.students = {}

st.set_page_config(page_title="Student Result Manager", page_icon="🎓")

st.title("🎓 Student Result Manager")
st.write("Manage student marks and check grades easily.")

menu = st.sidebar.selectbox(
    "Choose an Option",
    ["Add Student", "View Students", "Check Results"]
)

# Add Student
if menu == "Add Student":

    st.header("Add Student")

    name = st.text_input("Enter Student Name")
    marks = st.number_input("Enter Student Marks", min_value=0, max_value=100)

    if st.button("Add Student"):

        if name.strip() == "":
            st.warning("Please enter student name")
        else:
            st.session_state.students[name] = marks
            st.success("Student added successfully!")

# View Students
elif menu == "View Students":

    st.header("Student Records")

    if not st.session_state.students:
        st.warning("No students found")

    else:
        st.table({
            "Student Name": list(st.session_state.students.keys()),
            "Marks": list(st.session_state.students.values())
        })

# Check Results
elif menu == "Check Results":

    st.header("Check Student Result")

    if not st.session_state.students:
        st.warning("No students found")

    else:
        name = st.selectbox(
            "Select Student",
            list(st.session_state.students.keys())
        )

        if st.button("Check Grade"):

            marks = st.session_state.students[name]

            st.subheader(f"Marks: {marks}")

            if marks >= 90:
                st.success("Grade: A - Excellent Performance!")

            elif marks >= 80:
                st.info("Grade: B - Good Performance!")

            elif marks >= 70:
                st.info("Grade: C - Satisfactory Performance!")

            elif marks >= 60:
                st.warning("Grade: D - Needs Improvement!")

            else:
                st.error("Grade: F - Failed. Better Luck Next Time!")


