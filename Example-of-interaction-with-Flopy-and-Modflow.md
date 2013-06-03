##  Introduction

[Flopy](http://code.google.com/p/flopy/) provides a python interface for the USGS [Modflow](http://water.usgs.gov/nrp/gwsoftware/modflow.html) model. In this example, we illustrate the potential of Qgridder as a Qgis based preprocessor for Flopy. We consider the propagation of the tidal signal in a theoretical island. The simulation is transient, sea level is imposed at the coast of the island.

## Requirements  :
* Download and install [Qgis 1.8](http://www.qgis.org/) 
* Download and install [Qgridder](https://github.com/apryet/Qgridder) 
* Download [Flopy](http://code.google.com/p/flopy/) 
* Download the example dataset [here](https://github.com/apryet/Qgridder/wiki/demo_flopy_qgis.zip).

There is no need to install an independent python distribution. Qgis contains its own python distribution.

## Grid construction

Load "island.shp" and start the Qgridder plugin. From the Qgridder "Build New Grid" tab, select the layer "island" and click "Update Extents from layer". Set grid resolution to 50 m. Set the output path and click "Build grid". The grid is ready.

## Grid numbering (optional) 

Go to the Qgridder "Pre-processing" tab. Check that "Model type" is set to "Modflow" at the top of the window. Click "Proceed to numbering". This will add fields ROW and COL to the grid attribute table.

## Setting of IBOUND

1. IBOUND of active cells must be set to 1. In Qgis, open the menu Vector / Research Tools / Select by Location. Select features in the grid layer that intersect features in the island layer. Open the grid layer attribute table, start editing, and click the calculator icon. Check "Create new field",  set "Name" to IBOUND, "Type" to Whole number (integer), and "Width" to 10. Type 1 in the "expression" text box below. Click OK in the calculator, remain in the attribute table.
2. IBOUND of inactive cells must be set to 0. From the grid attribute table, click "invert selection". Open the calculator, check "Update existing field" and set IBOUND of selected features to 0.

![Grid construction](https://github.com/apryet/Qgridder/wiki/fig/tqgridder_snapshot1.png)

## Pre-processing with Flopy from the Qgis console

![image](https://github.com/apryet/Qgridder/wiki/fig/Qgridder_snapshot1.png)

# Preprocessing with Flopy from the Qgis console

Subsequent pre-rocessing steps must be completed from the Qgis python console. Available from the menu Plugin / Python Console. The whole python script is available [here](wiki/demo/demo_flopy_qgis.py), but the principal Qgridder python commands are detailed hereafter.

Before running the commands detailed hereafter, you must set a variable pointing to the grid layer. First select the grid layer in the layer list panel, and type : 

```
gridLayer = qgis.utils.iface.activeLayer()
```

### Get nrow, ncol  : 

```
nrow, ncol =  qgridder_utils.get_rgrid_nrow_ncol(gridLayer)
```

### Get delc, delr : 

```
delr, delc = qgridder_utils.get_rgrid_delr_delc(gridLayer)
```

Following a flopy standard, delr and delc will be scalars for regular grid, list otherwise.

### Get any layer parameter :

This can be used to set any modflow distributed variable (IBOUND, TRANS, ...)

ibound = qgridder_utils.get_param(gridLayer, output_type = 'array', fieldName = 'IBOUND')

### Get any list parameter : 

This can be used to set boundary conditions. Note that you must first select the cells of interest in the grid layer.

```
bcells = qgridder_utils.get_param(gridLayer, output_type = 'list', layer = 1)
```

### Get cell coordinates

This can be used for post-processing purposes.

```
cx = qgridder_utils.get_param(gridLayer, output_type = 'array', fieldName = 'CX')
cy = qgridder_utils.get_param(gridLayer, output_type = 'array', fieldName = 'CY')
```

## Post-processing 

The result may be visualized with an animated gif. The python script is avaiable [here](wiki/demo/demo_flopy_qgis_anim_gif.py).

![Grid construction](https://github.com/apryet/Qgridder/wiki/fig/tide_island.gif)

