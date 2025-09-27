from jinja2 import Template



from jinja2 import Template

subject = 1 
#here chage the conditionid the cource is jija only the if condition is run
 #{% if sub == "jinja" %}

temp = """ 
{% if i in sub %}
 My course is {{ sub }}
{% else %}
 My course is different
{% endif %}
"""

made_temp = Template(temp)
output = made_temp.render(sub=subject)
print(output)