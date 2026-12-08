student_properties = {
    'name': 'thisanda',
    'age': '20',
    'job': 'student',
}
 
print(student_properties['name'])

student_properties['age'] = 21  # modifying the value of the 'age' key
student_properties['city'] = 'New York'  # adding a new key-value pair

for key, value in student_properties.items():
    print(key, value)

ec2_instances_info = [
    {
        'name': 'thisanda_instance',
        'id': '208964',
        'type': 't2.micro',
    },
    {
        'name': 'mellow_instance',
        'id': '208965',
        'type': 't3.med',
    }
]
print(ec2_instances_info[0]['name'])  # Accessing the name of the first student
print(ec2_instances_info[1]['type'])  # Accessing the name of the second student