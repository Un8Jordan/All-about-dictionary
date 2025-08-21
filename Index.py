student_data = {'ID1':
{'name':['Unnat'],
'subject_integration': ['English , Hindi , Maths']
},

'ID2':
{'name':['Jack'],
'class': ['X'],
'subject_integration': ['English , Hindi , Maths']
},

'ID3':
{'name':['Sara'],
'class': ['X'],
'subject_integration': ['English , Hindi , Maths']
},

'ID4':
{'name':['Aukshavant'],
'class': ['X'],
'subject_integration': ['English , Hindi , Maths']
},
}

result = {}

for key,value in student_data.items():
    if value not in result.values():
        result[key] = value

        print(result)