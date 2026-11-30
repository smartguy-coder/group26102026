

# 3           4          5
# 00110011 + 00110100  + 00110101  - 24

# 001100 + 110011 + 010000 + 110101  - 24
#  1         g          k      2
# 00110011 + 00110100  + 00110101 + 00111111 - 32

import base64


string = '111]їїї'
string_byte = string.encode()
# print(string_byte)
#
# decode = string_byte.decode()
# print(decode)

encode = base64.b64encode(string_byte)
print(encode)

decode = base64.b64decode(encode)
print(decode)

html_template = """
<img src='data:image/png;base64,{image}'>
"""

with open('1.png', mode='rb') as file:
    image_bytes = file.read()
    print(image_bytes)

    image_base64 = base64.b64encode(image_bytes)
    print(image_base64)
    image_base64_decode = image_base64.decode('ascii')

    with open('index.html', mode='w', encoding='utf-8') as html_file:
        content = html_template.format(image=image_base64_decode)
        html_file.write(content)










