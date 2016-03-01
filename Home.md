This Qgis plugin aims to :
* Provide a flexible tool to create grids (regular grid for Modflow, nested grids for Newsam, ...).
* Provide preprocessing capabilities for groundwater models with a set of functions callable from the Qgis python console.

Your [comments and corrections are welcome](https://github.com/apryet/Qgridder/issues).

To **install Qgridder**, see [installation instructions](wiki/Installation)

To **explore the capabilities of Qgridder** as a modflow preprocessor visit the [example page](wiki/Example-of-interaction-with-Flopy-and-Modflow) and the [tutorial for steady state simulation](wiki/Tutorial-steady-state-simulation) 

## With this Qgis plugin, you can : 

### **Build regular grids**
![Grid construction](wiki/fig/grid_construction.png)

### **Refine grids following topology rules of**

* _Regular grids_ (e.g. Modflow) 

![Grid refinement Modflow](wiki/fig/grid_refinement_modflow.png)

* _Nested grids with max 2 neighbors / border (e.g. Modflow USG)

![Grid refinement Modflow](wiki/fig/grid_refinement_newsam.png)

Just follow [installation instructions](https://github.com/apryet/Qgridder/wiki/Installation)
