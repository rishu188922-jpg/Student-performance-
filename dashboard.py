import ipywidgets as widgets
from IPython.display import display, clear_output, HTML
import matplotlib.pyplot as plt
import pandas as pd

# --------------------------------------------
# LOAD YOUR DATA
# --------------------------------------------
# Example:
# df = pd.read_excel("student_data.xlsx")

# --------------------------------------------
# GLOBAL VARIABLE
# --------------------------------------------
current_selected_student_data = None

# --------------------------------------------
# DASHBOARD WIDGETS
# --------------------------------------------
dashboard_output = widgets.Output()
student_ids = df['StudentID'].unique().tolist()

student_id_dropdown = widgets.Dropdown(
    options=student_ids,
    value=student_ids[0],
    description='Select Student ID:',
    disabled=False,
)

# Query widgets
query_input = widgets.Textarea(
    value='',
    placeholder='Type your query here (e.g., "What is my highest mark?")',
    description='Your Query:',
    disabled=False,
    layout=widgets.Layout(width='auto', height='auto')
)

query_button = widgets.Button(
    description='Submit Query',
    disabled=False,
    button_style='info',
    tooltip='Click to submit your query',
    icon='send'
)

query_output = widgets.Output()

# --------------------------------------------
# QUERY BUTTON FUNCTION
# --------------------------------------------
def on_query_button_click(b):
    with query_output:
        clear_output(wait=True)
        display(HTML("<p><b>Query received:</b> {}</p><p><i>(Query processing logic not yet implemented)</i></p>".format(query_input.value)))

query_button.on_click(on_query_button_click)

# --------------------------------------------
# MAIN STUDENT SELECTION LOGIC
# --------------------------------------------
def on_student_id_change(change):
    global current_selected_student_data

    with dashboard_output:
        clear_output(wait=True)
        selected_student_id = change['new']
        selected_student_data = df[df['StudentID'] == selected_student_id]

        current_selected_student_data = selected_student_data.copy()

        if not selected_student_data.empty:
            subjects = ['Maths', 'Science', 'English', 'SocialStudies', 'Computer']
            subject_marks = selected_student_data[subjects].iloc[0]

            attendance_percentage = selected_student_data['Attendance (%)'].iloc[0]

            fig, axes = plt.subplots(1, 2, figsize=(14, 5))

            # Performance chart
            axes[0].bar(subject_marks.index, subject_marks.values, color='skyblue')
            axes[0].set_xlabel('Subjects')
            axes[0].set_ylabel('Marks')
            axes[0].set_ylim(0, 100)
            axes[0].set_title('Subject Performance')

            for i, v in enumerate(subject_marks.values):
                axes[0].text(i, v + 2, str(v), ha='center', va='bottom')

            # Attendance chart
            axes[1].bar('Attendance (%)', attendance_percentage, color='lightcoral')
            axes[1].set_xlabel('Metric')
            axes[1].set_ylabel('Percentage')
            axes[1].set_ylim(0, 100)
            axes[1].set_title('Attendance Percentage')
            axes[1].text(0, attendance_percentage + 2, str(attendance_percentage), ha='center', va='bottom')

            plt.tight_layout()
            plt.show()

            # Extract values
            total_marks = selected_student_data['Total Marks'].iloc[0]
            average_marks = selected_student_data['Average Marks'].iloc[0]
            performance_category = selected_student_data['Performance Category'].iloc[0]
            discipline_rating = selected_student_data['Discipline Rating (1-5)'].iloc[0]

            html_output_results = """
            <h3>Student Key Results and Remarks</h3>
            <table style='width:50%; border-collapse: collapse; border: 1px solid #ddd;'>
                <tr style='background-color:#f2f2f2;'>
                    <th style='padding: 8px; border: 1px solid #ddd;'>Metric</th>
                    <th style='padding: 8px; border: 1px solid #ddd;'>Value</th>
                </tr>
                <tr><td>Total Marks</td><td>{}</td></tr>
                <tr><td>Average Marks</td><td>{:.2f}</td></tr>
                <tr><td>Performance Category</td><td>{}</td></tr>
                <tr><td>Discipline Rating (1-5)</td><td>{}</td></tr>
            </table>
            """.format(total_marks, average_marks, performance_category, discipline_rating)

            display(HTML(html_output_results))
            display(selected_student_data)

student_id_dropdown.observe(on_student_id_change, names='value', type='change')

# --------------------------------------------
# FINAL DASHBOARD LAYOUT
# --------------------------------------------
dashboard_layout = widgets.VBox([
    student_id_dropdown,
    dashboard_output,
    widgets.HTML("<h3>Ask a Query about Student Performance:</h3>"),
    query_input,
    query_button,
    query_output
])

display(dashboard_layout)

on_student_id_change({'new': student_id_dropdown.value})

print("Dashboard with global student data storage and query placeholder initialized.")
