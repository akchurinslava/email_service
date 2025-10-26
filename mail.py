from email.message import EmailMessage
import smtplib
from string import Template
from pathlib import Path


my_email = EmailMessage()

html_template = Template(
    Path('python_docker_email/templates/index.html').read_text())
html = html_template.substitute({'name': 'Python', 'date': 'today'})

my_email['from'] = 'Test'
my_email['to'] = 'test@gmail.com'
my_email['subject'] = 'Hello from Python'
my_email.set_content(html, 'html')

with open('python_docker_email/images/test.png', 'rb') as img:
    image_data = img.read()
    my_email.add_attachment(image_data, maintype='image',
                            subtype='png', filename='test.png')

with smtplib.SMTP(host='localhost', port=2525) as smtp_server:
    smtp_server.ehlo()
    smtp_server.send_message(my_email)
    print('Email was sent')
