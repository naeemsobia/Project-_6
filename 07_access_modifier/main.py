class Employee:
    def __init__(self, name, salary, ssn):
        self.name = name #public variable
        self._salary = salary #protected variable
        self.__ssn = ssn #private variable

if __name__ == "__main__":
    emp = Employee("Sami", "40,000", "123_45_678")
    #access public variable
    print("Public:", emp.name)
    print("Protected:", emp._salary)
    print("Private:", emp.__ssn)

     