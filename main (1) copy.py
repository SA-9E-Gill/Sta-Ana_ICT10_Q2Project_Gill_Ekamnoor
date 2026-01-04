from pyscript import display, document

# Club information stored in a dictionary
club_info = {
    "volleyball": {
        "name": "Volleyball Varsity",
        "description": "This team represents the school in volleyball games and tournaments.",
        "meeting_time": "Practices are held from Monday to Friday, 4:00–6:00 PM",
        "location": "School gym",
        "advisor": "Coach Ramirez",
        "members": 15
    },
    "dance": {
        "name": "Dance Club",
        "description": "A club for students who enjoy dancing and performing in school events.",
        "meeting_time": "Every Tuesday and Thursday, 4:00–6:00 PM",
        "location": "Dance studio",
        "advisor": "Ms. Dela Cruz",
        "members": 25
    },
    "basketball": {
        "name": "Basketball Club",
        "description": "This club helps students improve their basketball skills and teamwork.",
        "meeting_time": "Monday, Wednesday, and Friday, 4:30–6:30 PM",
        "location": "Basketball court",
        "advisor": "Coach Mendoza",
        "members": 18
    },
    "badminton": {
        "name": "Badminton Club",
        "description": "A club for students who want to learn and play badminton.",
        "meeting_time": "Every Wednesday, 3:30–5:30 PM",
        "location": "Covered court",
        "advisor": "Mr. Lim",
        "members": 16
    },
    "football": {
        "name": "Football Club",
        "description": "Students train together to build skills, teamwork, and fitness through football.",
        "meeting_time": "Every Tuesday and Thursday, 4:00–6:00 PM",
        "location": "Football field",
        "advisor": "Coach Santos",
        "members": 20
    }
}

# Function to display the selected club information
def show_club_info(event):
    club = document.getElementById("club-select").value
    document.getElementById("club-info").innerHTML = ""

    if club == "":
        display("Please select a club first.", target="club-info")
        return

    info = club_info[club]

    output = f"""
{info['name']}
--------------------
Description: {info['description']}
Meeting Time: {info['meeting_time']}
Location: {info['location']}
Club Moderator: {info['advisor']}
Number of Members: {info['members']}
"""

    display(output, target="club-info")
