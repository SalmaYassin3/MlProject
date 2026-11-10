from setuptools import find_packages,setup
from typing import List


HYPEN_E_DOT = "-e ."

def get_requirement(file_path:str)-> List[str]:
    ##this function will return the list of requirements
    requirements=[]
    with open(file_path) as file_obj:
        requirements=file_obj.readlines()
        requirements=[req.replace("\n","") for req in requirements]

        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)

        return requirements
    
setup(
name="mlproject",
version="0.0.1",
author="Salma Yassin",
author_email="salmaayassin236@gmail.com",
packages=find_packages(where="src"),
package_dir={"":"src"},
install_requires=get_requirement("requirements.txt")
)