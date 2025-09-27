from jinja2 import Template
Products = [
    {'product_id': '101', 'prod_name': 'legion', 'type': 'laptop', 'producer': 'Lenovo'},
    {'product_id': '102', 'prod_name': 'S21pro', 'type': 'cellphone', 'producer': 'Samsung'},
    {'product_id': '103', 'prod_name': 'iphone13', 'type': 'cellphone', 'producer': 'Apple'},
    {'product_id': '104', 'prod_name': 'TabA7', 'type': 'tablet', 'producer': 'Samsung'},
    {'product_id': '105', 'prod_name': 'Ideapad', 'type': 'laptop', 'producer': 'Lenovo'},
    {'product_id': '106', 'prod_name': 'ipad', 'type': 'tablet', 'producer': 'Apple'},
    {'product_id': '107', 'prod_name': 'NoteA7', 'type': 'cellphone', 'producer': 'Xiaomi'},
    {'product_id': '108', 'prod_name': 'Tab4', 'type': 'tablet', 'producer': 'Lenovo'},
    {'product_id': '109', 'prod_name': 'Macbook', 'type': 'laptop', 'producer': 'Apple'},
    {'product_id': '110', 'prod_name': 'miNotebook', 'type': 'laptop', 'producer': 'Xiaami'},
    {'product_id': '111', 'prod_name': 'M21', 'type': 'cellphone', 'producer': 'Samsung'},
    {'product_id': '101', 'prod_name': 'A7000', 'type': 'cellphone', 'producer': 'Lenovo'}
]
File=open('base.html','r')
temp=File.read()
File.close()
#print(temp)

made_temp=Template(temp)
output=made_temp.render(Products=Products)
#print(output)

File=open('index.html','w')
File.write(output)
File.close
