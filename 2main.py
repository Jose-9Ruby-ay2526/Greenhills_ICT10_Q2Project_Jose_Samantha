from pyscript import document

# ICT Club members
grade_7 = {'Samantha Jose', 'Maria Santos'}
grade_8 = {'John Smith', 'Alex Cruz'}
grade_9 = {'Patricia Star', 'James Lee'}
grade_10 = {'Nick Gurt', 'Sofia Reyes'}

# Members added during this session
new_members = set()

def check_member(event):
    first_name = document.getElementById('first_name').value.strip()
    last_name = document.getElementById('last_name').value.strip()
    result = document.getElementById('result')

    if not first_name or not last_name:
        result.innerHTML = 'Please enter both your first and last name.'
        return

    full_name = f'{first_name} {last_name}'
    members = grade_7 | grade_8 | grade_9 | grade_10 | new_members

    if full_name in members:
        result.innerHTML = f'<b>{full_name}</b> is already an ICT Club member! 💗'
    else:
        new_members.add(full_name)
        members = grade_7 | grade_8 | grade_9 | grade_10 | new_members
        result.innerHTML = (
            f'Member Added: <b>{full_name}</b><br><br>'
            f'Total Members: {len(members)}'
        )
