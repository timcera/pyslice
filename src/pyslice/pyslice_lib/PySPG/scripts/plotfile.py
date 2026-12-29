#
#  This script plots all the specified files
#  outputed by a {}-something directive in a recoursive-directory
#

# Third party imports
from PySPG import Agrizer

#
# Specifies the grace format of the x axis
#

xlabel = "\\f{Times-Italic}t"
#
# Specifies the name of the last variable considered
# before plotting
#
extension = "psd"
size = 3

histvec = [f"{i}{{gama}}.{extension}" for i in range(size)]

# configuration File
inputFile = "param.dat"


# WARNING YOU MUST SPECIFY THE DIRECTORY WHERE PySPG LIVES
PySPGPATH = "/t/users1/tessonec/devel/"


for histvar in histvec:
    with open(inputFile, encoding="utf8") as infi:
        p2 = Agrizer(infi.readlines())

    p2.xlabel = xlabel
    p2.ylabel = f"\\f{{Times-Italic}}P\\f{{}}({xlabel}\\f{{}})"
    p2.yscale = "Logarithmic"
    p2.doit(pattern=histvar)
