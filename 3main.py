from pyscript import document

elements = {
    "H": {"name": "Hydrogen", "number": 1, "mass": 1.008},
    "O": {"name": "Oxygen", "number": 8, "mass": 15.999},
    "CL": {"name": "Chlorine", "number": 17, "mass": 35.45},
    "NE": {"name": "Neon", "number": 10, "mass": 20.180},
    "RN": {"name": "Radon", "number": 86, "mass": 222}
}

def findMetrics(event=None):
    symbol = document.getElementById("searchField").value.strip().upper()
    output = document.getElementById("dataView")

    if symbol in elements:
        item = elements[symbol]
        output.innerHTML = f'''
            <div><span>Symbol:</span> <strong>{symbol.title()}</strong></div>
            <div><span>Element Name:</span> <strong>{item['name']}</strong></div>
            <div><span>Atomic Number:</span> <strong>{item['number']}</strong></div>
            <div><span>Atomic Mass:</span> <strong>{item['mass']}</strong></div>
        '''
    else:
        output.innerHTML = '''
            <div style="color: #d98da2; text-align: center;">
                Could not locate that symbol in the database.
            </div>
        '''
