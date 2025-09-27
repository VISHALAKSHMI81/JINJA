from jinja2 import Template
#step 1:create text
#for loop used for this line
data=["programmer","Analyst","tester"]
temp=""""
    {% for i in profession %}
      {% if "a" in i %}
           {{i}}
       {% endif %}
    {% endfor %}
"""
#STEP 2:USE TEMPLATE FUNCTION

made_temp=Template(temp)

#STEP 3 :Render with data

output=made_temp.render(profession=data)
print(output)
