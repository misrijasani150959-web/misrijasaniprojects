import streamlit as st
import pandas as pd
import plotly.express as px
import statistics

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Employee Management System",
    page_icon="👨‍💼",
    layout="wide"
)

# --------------------------------
# INITIAL EMPLOYEE DATA
# --------------------------------

data = {
    "Employee ID": [101, 102, 103, 104, 105, 106],
    "Name": ["Krish", "Meet", "Pranav", "Het", "Riya", "Aarav"],
    "Age": [25, 24, 23, 22, 26, 27],
    "Department": ["IT", "CSE", "EC", "MBA", "IT", "HR"],
    "Salary": [25500, 24500, 23500, 22500, 30000, 28000]
}

# Store data in session state
if "employees" not in st.session_state:
    st.session_state.employees = pd.DataFrame(data)

df = st.session_state.employees

# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("🏢 EMS Dashboard")
st.sidebar.write("Employee Management System")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Employee Records", "Manage Employees"]
)

st.sidebar.divider()
st.sidebar.caption("Developed using Python & Streamlit")

# --------------------------------
# DASHBOARD PAGE
# --------------------------------

if page == "Dashboard":

    st.title("👨‍💼 Employee Management Dashboard")
    st.write("Welcome to the Employee Analytics System")

    st.success("Dashboard is running successfully!")

    # KPI CALCULATIONS

    total_employees = len(df)
    total_salary = df["Salary"].sum()
    average_salary = df["Salary"].mean()
    average_age = df["Age"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Employees", total_employees)
    col2.metric("Total Salary", f"₹{total_salary:,.0f}")
    col3.metric("Average Salary", f"₹{average_salary:,.0f}")
    col4.metric("Average Age", f"{average_age:.1f} years")

    st.divider()

    st.subheader("📊 Employee Analytics")

    if not df.empty:

        chart1, chart2 = st.columns(2)

        with chart1:
            dept_count = (
                df.groupby("Department")
                .size()
                .reset_index(name="Employees")
            )

            fig1 = px.pie(
                dept_count,
                names="Department",
                values="Employees",
                title="Department-wise Employees",
                hole=0.4
            )

            st.plotly_chart(fig1, use_container_width=True)

        with chart2:
            fig2 = px.bar(
                df,
                x="Name",
                y="Salary",
                color="Department",
                title="Employee-wise Salary",
                labels={"Salary": "Salary (₹)"}
            )

            st.plotly_chart(fig2, use_container_width=True)

        st.subheader("💰 Salary Distribution")

        fig3 = px.histogram(
            df,
            x="Salary",
            nbins=10,
            title="Employee Salary Distribution"
        )

        st.plotly_chart(fig3, use_container_width=True)

        st.subheader("📈 Salary Statistics")

        stat_col1, stat_col2, stat_col3 = st.columns(3)

        stat_col1.metric(
            "Maximum Salary",
            f"₹{df['Salary'].max():,.0f}"
        )

        stat_col2.metric(
            "Minimum Salary",
            f"₹{df['Salary'].min():,.0f}"
        )

        stat_col3.metric(
            "Median Salary",
            f"₹{df['Salary'].median():,.0f}"
        )

    else:
        st.info("No employee records available.")

# --------------------------------
# EMPLOYEE RECORDS PAGE
# --------------------------------

elif page == "Employee Records":

    st.title("📋 Employee Records")
    st.write("View and filter all employee information.")

    if not df.empty:

        search = st.text_input("🔍 Search Employee by Name")

        departments = ["All"] + sorted(
            df["Department"].unique().tolist()
        )

        selected_department = st.selectbox(
            "Filter by Department",
            departments
        )

        filtered_df = df.copy()

        if search:
            filtered_df = filtered_df[
                filtered_df["Name"].str.contains(
                    search, case=False, na=False
                )
            ]

        if selected_department != "All":
            filtered_df = filtered_df[
                filtered_df["Department"] == selected_department
            ]

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        st.write(f"Showing {len(filtered_df)} employee records")

        csv = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Employee Data",
            data=csv,
            file_name="employee_records.csv",
            mime="text/csv"
        )

    else:
        st.info("No employee records available.")

# --------------------------------
# MANAGE EMPLOYEES PAGE
# --------------------------------

elif page == "Manage Employees":

    st.title("⚙️ Manage Employees")
    st.write("Add new employees or delete existing records.")

    st.subheader("➕ Add New Employee")

    with st.form("employee_form"):

        name = st.text_input("Employee Name")

        age = st.number_input(
            "Employee Age",
            min_value=18,
            max_value=100,
            value=22
        )

        department = st.selectbox(
            "Department",
            ["IT", "CSE", "EC", "MBA", "HR", "Finance", "Marketing"]
        )

        salary = st.number_input(
            "Monthly Salary (₹)",
            min_value=0,
            value=20000,
            step=1000
        )

        submitted = st.form_submit_button("Add Employee")

        if submitted:

            if not name.strip():
                st.error("Please enter employee name.")

            elif salary <= 0:
                st.error("Please enter a valid salary.")

            else:
                new_id = (
                    int(df["Employee ID"].max()) + 1
                    if not df.empty else 101
                )

                new_employee = pd.DataFrame([{
                    "Employee ID": new_id,
                    "Name": name.strip(),
                    "Age": age,
                    "Department": department,
                    "Salary": salary
                }])

                st.session_state.employees = pd.concat(
                    [st.session_state.employees, new_employee],
                    ignore_index=True
                )

                st.success(
                    f"Employee {name} added successfully!"
                )

                st.rerun()

    st.divider()

    st.subheader("🗑️ Delete Employee")

    if not df.empty:

        employee_options = {
            f"{row['Employee ID']} - {row['Name']}":
            row["Employee ID"]
            for _, row in df.iterrows()
        }

        selected_employee = st.selectbox(
            "Select Employee",
            list(employee_options.keys())
        )

        if st.button("Delete Employee", type="primary"):

            employee_id = employee_options[selected_employee]

            st.session_state.employees = (
                st.session_state.employees[
                    st.session_state.employees["Employee ID"]
                    != employee_id
                ].reset_index(drop=True)
            )

            st.success("Employee deleted successfully!")

            st.rerun()

    else:
        st.info("No employees available to delete.")

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Employee Management System | Created with Python, "
    "Pandas, Plotly and Streamlit"
)
