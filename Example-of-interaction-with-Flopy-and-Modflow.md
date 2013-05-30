[Flopy](http://code.google.com/p/flopy/) provides a python interface for the USGS [Modflow](http://water.usgs.gov/nrp/gwsoftware/modflow.html) model. In this example, we illustrate the potential of Qgridder as a Qgis based pre-processor for Flopy.

# Requirements  :
* Download and install [Qgis 1.8](http://www.qgis.org/) 
* Download and install [Qgridder](https://github.com/apryet/Qgridder) 
* Download [Flopy](http://code.google.com/p/flopy/) 
* Download the example dataset HERE.

# GIS pre-processing :

Start Qgis and make a grid fitting the extent of the island (Santa Cruz, Galapagos).

![Grid construction](wiki/fig/qgridder_snapshot1.png)


![image](https://github.com/apryet/Qgridder/wiki/fig/Qgridder_snapshot1.png)

# Pre-processing with Flopy from the Qgis console

Open the Qgis python console with the menu Plugins / Python Console.

```
# Load python package
import numpy as np 
import matplotlib.pyplot as plt
import os
import time
import sys

# path to flopy source code 
sys.path.append('/Users/apryet/Programmes/flopy/svn/')
# load flopy
from flopy2.modflow import *
from flopy2.utils import *
import qgridder_utils

# add path to Qgirdder source code
sys.path.append('/Users/apryet/Programmes/PyQgis/Qgridder/')

# set current directory
os.chdir('/Users/apryet/Programmes/flopy/test')

```











