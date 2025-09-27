from jinja2 import Template
#step 1:create text
#for loop used for this line
data=["programmer","Analyst","tester"]
temp=""""
<!DOCTYPE html>
<html> leng="en">   
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width,initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <h1>My name is {{name}}</h1>
    <h1>I live in {{place}}</h1>
    {% for item in profession %}
    <h1>I am an {{item}}</h1>
    {% endfor %}
</body>
</html>
"""
#STEP 2:USE TEMPLATE FUNCTION

made_temp=Template(temp)

#STEP 3 :Render with data

output=made_temp.render(name="visha",place="sivakasi",profession=data)
print(output)
