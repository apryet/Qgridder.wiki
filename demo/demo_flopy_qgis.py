# NOTE :  All these commands must be executed from the Qgis Python Console 

# Load python package
import numpy as np 
import matplotlib.pyplot as plt
import os
import time
import sys

# path to flopy source code 
sys.path.append('/Users/apryet/Programmes/flopy/svn/')
# add path to Qgridder source code
sys.path.append('/Users/apryet/Programmes/PyQgis/Qgridder/')

# load flopy and qgridder
from flopy2.modflow import *
from flopy2.utils import *
import qgridder_utils

# set current directory for output files
os.chdir('/Users/apryet/Programmes/flopy/test')

# ------------ Preprocessing ------------
name = 'demo_flopy_qgis'
# NOTE : AT THIS STEP, THE GRID LAYER MUST
# BE SELECTED IN THE QGIS LAYER LIST PANEL
gridLayer = qgis.utils.iface.activeLayer()

# ------------ Model geometry ------------
# Model height
#H = 100.0 

# -- Spatial discretization

# Number of layers (along height)
nlay = 1
# Number of rows (along width)
nrow, ncol =  qgridder_utils.get_rgrid_nrow_ncol(gridLayer)

# Set bottom
top= 0
botm = -100

# delc, delrow
delr, delc = qgridder_utils.get_rgrid_delr_delc(gridLayer)

# Set ibound 3D array
ibound = qgridder_utils.get_param(gridLayer, output_type = 'array', fieldName = 'IBOUND')

# Initial head 2D array (2D?)
h0 = 0
hstart = h0*np.ones((nlay, nrow, ncol)) 

# -- Aquifer properties, options for BCF : 
laycon = 0

# Transmissivity
T = 0.01
# Storage coefficient
S=0.01

# -- Temporal discretization

# number of periods
nper = 24*6*10 # 10 days
# lengths of stress periods, scalar or array of length nper
perlen=600 # 10 min
# nature of periods (scalar/array)
steady = False
# number of time step by period (scalar/array)
nstp = 1
# time step multiplier
tsmult = 1
# time units (0:undef, 1:seconds, 2:minutes, 3:hours, 4:days, 5:years)
itmuni = 1
# length units (0:undef, 1:feet, 2:meters, 3:centimeters)
lenuni = 2

# -- Boundary condition

# tidal wave (time in sec, h in meter)
# generic sine tidal signal
def tide(t):
    return(np.sin(2*np.pi/(12.42*3600)*t))

# fill layer_row_column_shead_ehead
# Coordinates of fixed-head cells

# NOTE : You must select the cells located at the island coast. 
# From the Qgis menu Vector / Research Tools / Selected by location
# Select features in "grid_50m" that intersect features in "coast".

bcells = qgridder_utils.get_param(gridLayer, output_type = 'list', layer = 1)

layer_row_column_shead_ehead = []

for n in range(1,nper+1):
    bn = []
    # compute head at period start and end
    stime = perlen*(n-1)
    etime = perlen*n
    shead = tide(stime)
    ehead = tide(etime)
    # iterate over boundary cells
    for cell in bcells :
	# syntax : bcn = [nlay, nrow, ncol, shead, ehead]
	bcn = [ cell[0], cell[1], cell[2], shead, ehead]
	bn.append(bcn)
    layer_row_column_shead_ehead.append(bn)


# ------------ Model set up and run with Flopy ------------

# New model
ml = Modflow(modelname=name, exe_name='/Users/apryet/Programmes/modflow/mf2005/src/mf2005', version='mf2005',silent=0) 

# DIS (Discretization) package
discret = ModflowDis(ml,nlay=nlay, nrow=nrow, ncol=ncol, nper=nper, delr=delr, delc=delc, perlen=perlen, nstp=nstp, tsmult=tsmult, steady=steady, itmuni=itmuni, lenuni=lenuni)
	
# BAS package
bas = ModflowBas(ml,ibound=ibound,strt=hstart) 

# CHD (Fixed head boundary condition)
pbc = ModflowPbc(ml, layer_row_column_shead_ehead=layer_row_column_shead_ehead, cosines=[])

# BCF (Block-centered Flow) package
bcf = ModflowBcf(ml,laycon=laycon,tran=T,sf1=S)

# Output control package
oc = ModflowOc(ml, save_head_every=1) 

# PCG package
pcg = ModflowPcg(ml)

# Write input files
ml.write_input()

# Run model
ml.run_model3()

# ------------ Post-processing ------------

# Note you may have to set compiler type.
# 'l' suits for OS X
mread = ModflowHdsRead(ml,compiler='l')
t,h,m = mread.read_all(name+'.hds')

#  Time-series at a given point : 
row = 7
col = 8

# tidal signal imposed as boundary condition :
times = np.array(range(0,nper*perlen,perlen))
tide_t = tide(times)
# get simulated heads
h_t = [ float(h_i[row, col]) for h_i in h] 

plt.hold(True)
plt.ion()
plt.plot(tide_t)
plt.plot(h_t)
plt.show()

