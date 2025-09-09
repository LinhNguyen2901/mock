"""  a system package manager to install a package like in the terminal """

""" Some packages have dependency package (install all dependency)"""

# Input? Output?
    # how does it look like?
    # example: install A --> how does it look like? Function (string? function?)
    # how does it know if the package is available 
    # edge case --> package A: B, C; B: D --> ??

"""
class PakageManager (installed: list/set, system: dictionary)
--> def install()
class Pakage (name: string, dependency: Package)

"""

# Class
    # Class? PakageManager + Package
    # What's inside?
        # Package: name? code? attribute? 
        # PackageManager: something special?

# Function  -- what function does it need
    # flow cua cai function (psesudocode)



class Package:
    def __init__(self):


class PackageManager:
    def __init__(self):


"""
a class package_manager
Constructor:
- List of the packages installed

Function to install the dependency
- Input: package_name (string)
- Check if package is already in the package_list
+ Duplicate => warning and do nothing
+ Check if package exists (assume there is a list of package and its dependency)
- Add that package to the list in package_manager
- Output: a message to user 

Function to display all the packages installed
- Output: A list 
"""

class PackageManager:
    def __init__(self):
        self.package_list = []
        self.package_available = {
            "Package1" : ["Dependency1", "Dependency2"],
             "Package2" : ["Dependency3"],
             "Package3" : ["Dependency4", "Dependency5"],
             "Package4" : [],
             "Dependency1": ["Dependency6"]}
    
    def display(self):
        return self.package_list

    def install(self, package_name):
        if package_name in self.package_list:
            return "This package has already been installed"
        if package_name not in self.package_available:
            return "Package not available"
        while 



Design a wordle game
A robot moving in a grid 
Warehouse distribution (manage things)