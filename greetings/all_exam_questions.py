# Question 1
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def apply_raise(self, percentage):
        # Increase the salary by a given percentage
        raise_amount = self.salary * (percentage / 100)
        self.salary += raise_amount
        return self.salary

    def __str__(self):
        return f"Employee Name: {self.name}, Salary: {self.salary:.2f}"


class Manager(Employee):
    def apply_raise(self, percentage):
        #increase the salary by a given percentage plus an additional 5%.

        super().apply_raise(percentage)  
        additional_raise = self.salary * 0.05
        self.salary += additional_raise
        return self.salary

    def __str__(self):
        return f"Manager Name: {self.name}, Salary: {self.salary:.2f}"


# Usage after raising
if __name__ == "__main__":
    emp = Employee("Osama", 60000)
    print(emp)  # Before raise
    emp.apply_raise(10)  
    print(emp)  # After raise

    mgr = Manager("Ghamdan", 10000)
    print(mgr)  # Before raise
    mgr.apply_raise(10)  # Apply a 10% raise
    print(mgr)  # After raise


# Question 2

def group_people_by_age(people):
    age_groups = {
        "under_20": [],
        "20-30": [],
        "31-40": [],
        "50_and_above": []
    }

    for person in people:
        age = person.get("age")
        name = person.get("name")

        if age < 20:
            age_groups["under_20"].append(name)
        elif 20 <= age <= 30:
            age_groups["20-30"].append(name)
   
        else:
            age_groups["50_and_above"].append(name)

    return age_groups

if __name__ == "__main__":
    people = [
        {"name": "Ali", "age": 22},
        {"name": "Reem", "age": 19},
        {"name": "Kamel", "age": 29},
  
    ]

    grouped_people = group_people_by_age(people)
    print(grouped_people)
    # print(people)


# Question 3

def count_words_in_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            words = content.split()
            word_count = len(words)
            return word_count
        
    except FileNotFoundError:
        print(f"The file at {file_path} was not found.")
        return None
    
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

if __name__ == "__main__":
    # Replace 'your_file.txt' with the path to your text file
    file_path = 'exam.txt'
    word_count = count_words_in_file(file_path)
    
    if word_count is not None:
        print(f"The number of words in the file is: {word_count}")





# def print_tangular(n):
#     for i in range(1, n+1):
#         print(i * "*")

# print_tangular(5)