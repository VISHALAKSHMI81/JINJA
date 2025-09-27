from jinja2 import Template

# Step 1: create data
numbers = [10, 20, 30, 40, 50]

# Step 2: create template
temp = """
<!DOCTYPE html>
<html lang="en">   
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width,initial-scale=1.0">
    <title>Number Example</title>
</head>
<body>
    <h1>My name is {{name}}</h1>
    <h1>I live in {{place}}</h1>
    {% for n in nums %}
    <h2>Number: {{n}}</h2>
    <h3>Square: {{n * n}}</h3>
    {% endfor %}
</body>
</html>
"""

# Step 3: use Template function
made_temp = Template(temp)

# Step 4: Render with data
output = made_temp.render(name="Visha", place="Sivakasi", nums=numbers)
print(output)
