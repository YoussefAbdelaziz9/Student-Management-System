input_choice=0
dict_student = {}

def get_rating(grade):
    if grade >= 85:
        return 'Excellent'
    elif grade >= 65:
        return 'Good'
    elif grade >= 50:
        return 'Pass'
    else:
        return 'Fail'


while input_choice != '5':
    print('Student Management System')
    print('1. Add student')
    print('2. Show all students')
    print('3. Search for a student')
    print('4. Statistics')
    print('5. Exit')

    input_choice=input('choose: ')

    if input_choice == '1':
        print('Add student')
        input_name=input('Enter student name: ').lower() 
        input_grade = int(input('Enter student grade: '))
        while input_grade > 100 or input_grade < 0:
            print('Invalid grade. Please enter a grade between 0 and 100.')
            input_grade = int(input('Enter student grade: '))
        dict_student[input_name] = input_grade


    elif input_choice == '2':
        print('Show all students')
        if dict_student:
            for name, grade in dict_student.items():
                print(f'{name}: {grade} ({get_rating(grade)})')
        else:
            print('No students available.')        

    elif input_choice == '3':
        print('Search for a student')
        input_name = input('Enter student name to search: ').lower()
        if input_name in dict_student:
            print(f'{input_name} has a grade of {dict_student[input_name]} ({get_rating(dict_student[input_name])})')
        else:
            print(f'{input_name} not found.')



    elif input_choice == '4':
        print('Statistics')
        if dict_student:
            grades = list(dict_student.values())
            print(f'Average grade: {sum(grades) / len(grades):.2f}')
            print(f'Highest grade: {max(grades)}')
            print(f'Lowest grade: {min(grades)}')
            passed = 0
            for grade in grades:
                if grade >= 50:
                    passed += 1
            print(f'Passed students: {passed}')
        else:
            print('No students available.')

    elif input_choice == '5':
            print('Goodbye!')
   
    else:
        print('Invalid choice. Please try again.')

    


