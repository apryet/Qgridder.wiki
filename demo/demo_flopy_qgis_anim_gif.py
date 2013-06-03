import mpl_toolkits.mplot3d.axes3d as p3
from matplotlib.ticker import LinearLocator, FormatStrFormatter
from matplotlib import cm

os.chdir('/Users/apryet/Programmes/flopy/test/anim_island/')

# Get coordinates of cell centroids 
cx = qgridder_utils.get_param(gridLayer, output_type = 'array', fieldName = 'CX')
cy = qgridder_utils.get_param(gridLayer, output_type = 'array', fieldName = 'CY')

# attaching 3D axis to the figure
fig = plt.figure()
ax = fig.gca(projection='3d')

# init plot
i = 0
X = cx
Y = cy
X.shape = Y.shape = (nrow, ncol)
ax.set_zlim(-0.1, 0.1)
ax.zaxis.set_major_locator(LinearLocator(10))
ax.zaxis.set_major_formatter(FormatStrFormatter('%.02f'))


# Generate series of png images
for i in range(100):
    Z = h[i]
    # Impose tidal signal to noflow cells (sea)
    Z = np.where(Z <= -999, Z[0,3], Z)
    Z.shape = (nrow, ncol)
    if i>0 : surf.remove()
    surf = ax.plot_surface(X, Y, Z, rstride=1, cstride=1, cmap=cm.coolwarm,
        linewidth=0, antialiased=False)
    ax.set_zlim(-1.1, 1.1)
    if i==0 : fig.colorbar(surf, shrink=0.5, aspect=5)
    name = "anim_%s.png" % i
    plt.savefig(name, dpi=128, format="png")


# UNIX shell script to convert a set of png to animated GIF : 
convert $(for a in *; do printf -- "-delay 15 %s " $a; done; ) result.gif


