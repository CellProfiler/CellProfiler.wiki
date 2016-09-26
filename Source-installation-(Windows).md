Note about Windows 64 Installation
----------------------------------

We've developed an unconventional method for installing the dependencies needed for the Windows 64 version that seems to be reliable and that has far fewer steps than the traditional method. You're welcome to try it: [Experimental-64-bit-Windows-developer-install](https://github.com/CellProfiler/CellProfiler/wiki/Experimental-64-bit-developer-install) Afterwards, you will need to install the javabridge and python-bioformats packages:

`   pip install javabridge`
`   pip install python-bioformats`

Accessing CellProfiler 2.0 Source Code
--------------------------------------

-   To obtain the source code from our GitHub repository, you will need to install Git: [instructions](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git)
-   For those adverse to command lines, we recommend using [GitHub for Windows](http://windows.github.com/) (GFW)
-   After installing GFW, to clone the CellProfiler GitHub repo, do the following:
    -   Browse to the CellProfiler GitHub[page](https://github.com/CellProfiler/CellProfiler)
    -   Drag the URL for the repository from your browser onto GFW.
    -   It should prompt for the location of the cloned repo. By default, it will place the repository under C:\\Users\\&lt;username&gt;\\Documents\\GitHub (in Windows 7/Vista). If you want to place it elsewhere, you can move the cloned folder to a location of your choosing. If you select "Open this repo" in GFW (click on the small right arrow), it will ask for the new location which you can specify with "Find It".

Downloading CellProfiler's libraries and dependencies
-----------------------------------------------------

-   Download and install packages for **[Python 2.7](http://www.python.org/download/)** on your machine (find the latest version less than 3.0, as 3.0+ is not yet supported).
    -   If using Windows do NOT use Python XY, as it only installs as 32 bit.
    -   When installing, it's a good idea to enable the "Add python to path" option
-   You need a Microsoft Compiler installed. 
    -   We have successfully used the free-of-charge [Microsoft Windows SDK](http://www.microsoft.com/en-us/download/details.aspx?displaylang=en&id=11310) for Windows Server 2008 and .NET Framework 3.5. Using Visual Studio 2008 Professional might work as well.
    -   When selecting options to install, make sure that "Windows Headers and Libraries" and "Visual C++ Compilers" under "Developer Tools" are checked.
    -   If the SDK installation fails with an error [5100](https://support.microsoft.com/en-us/kb/2717426), that means your computer has a newer version of the Visual C++ 2010 Redistributable installed. The solution is to uninstall any existing Visual C++ 2010 redistributables (both x86 as well as x64) from “Control Panel” > “Programs and Features”. 
    -   Once installed, set the system environment variables DISTUTILS\_USE\_SDK and MSSdk to 1 (see [here](http://docs.python.org/distutils/apiref.html#module-distutils.msvccompiler) for details). If they are not present, create them.
-   Install Microsoft Visual Studio. You can get the free Express version from [here](http://www.visualstudio.com/en-us/products/visual-studio-express-vs.aspx)
-   Install [Java](http://www.java.com/en/download/index.jsp) and the [Java Development Kit](http://www.oracle.com/technetwork/java/javase/downloads/index.html)

-   Install pip. Note that if you installed Python version 2.7.9 and up, pip is already installed with Python.
-   Most packages can be install online via pip. However, some cannot (yet). For each of the packages listed below, pip install them offline by:
    -   Obtain the packages from this [site](http://www.lfd.uci.edu/~gohlke/pythonlibs/)
    -   Open the Windows SDK Command Prompt (under Start Menu &gt; All Programs &gt; Microsoft Windows SDK)
    -   cd to where you've downloaded the .whl package
    -   Type `pip install <package-name>.whl`
-   The packages that need to be installed **offline** are
    1.  [NumPy](http://www.lfd.uci.edu/~gohlke/pythonlibs/#numpy): A Python extension which provides convenient and fast N-dimensional array manipulation. **Important note:** You will need to download the NumPy MKL version of the package for compatibility with Scipy.
    2.  [wxPython](http://www.lfd.uci.edu/~gohlke/pythonlibs/#wxpython): Provides bindings to the wxWidgets cross-platform toolkit. **You will need to install both wxPython and wxPython-common** (both available from the link). The later versions of 2.8+ and 3.0+ are not yet available on PyPi.
-   After installing the above, you can pip install the remaining packages online:
    1.  [Cython](http://www.lfd.uci.edu/~gohlke/pythonlibs/#cython): Generates C extensions to Python.
    2.  [MySQLdb](http://www.lfd.uci.edu/~gohlke/pythonlibs/#mysql-python): A Python interface to MySQL
    3.  [SciPy](http://www.lfd.uci.edu/~gohlke/pythonlibs/#scipy): A library of algorithms and mathematical tools for Python; depends on Numpy.
    4.  [Python Imaging Library (Pillow, not PIL)](http://www.lfd.uci.edu/~gohlke/pythonlibs/#pillow): Adds support for opening, manipulating, and saving many different image file formats in Python.
    5.  [Matplotlib](http://www.lfd.uci.edu/~gohlke/pythonlibs/#matplotlib): A plotting library similar to MATLAB
    6.  [H5py](http://www.lfd.uci.edu/~gohlke/pythonlibs/#h5py): for reading and writing HDF5 files
    7.  [Setuptools](http://www.lfd.uci.edu/~gohlke/pythonlibs/#setuptools) for downloading Python packages
    8. [ZMQ](http://www.lfd.uci.edu/~gohlke/pythonlibs/#pyzmq) Inter-process communication for multiprocessing mode.
    9. [pyreadline](http://www.lfd.uci.edu/~gohlke/pythonlibs/#pyreadline): Required by the PDB module - tools for unix-style single-line editing.
    10. [javabridge](http://www.lfd.uci.edu/~gohlke/pythonlibs/#javabridge): Our Python / Java bridge via the JVM.
    11. [python-bioformats](http://www.lfd.uci.edu/~gohlke/pythonlibs/#bioformats): Our connector to the OME Bio-Formats Java library.
    12. [centrosome](https://pypi.python.org/pypi/centrosome)
    13. [prokaryote](https://pypi.python.org/pypi/prokaryote)
    14. [Cellh5](http://www.lfd.uci.edu/~gohlke/pythonlibs/#cellcognition): Use Cellh5
    15. [inflect](http://www.lfd.uci.edu/~gohlke/pythonlibs/#misc)

</br>

-   (OPTONAL) Install these packages if you want to run [Ilastik](http://www.ilastik.org)
    1.  [Boost.Python](http://www.lfd.uci.edu/~gohlke/pythonlibs/#boost.python): C++ access from Python
    2.  [PyQt](http://www.lfd.uci.edu/~gohlke/pythonlibs/#pyq): UI framework used by Ilastik
    3.  [Vigra](http://www.lfd.uci.edu/~gohlke/pythonlibs/#vigra): Imaging library used by Ilastik
    4.  [PyOpenGL](http://www.lfd.uci.edu/~gohlke/pythonlibs/#pyopengl): Python binding of the 3-d OpenGL graphics library
    5.  [Qimage2ndarray](http://www.lfd.uci.edu/~gohlke/pythonlibs/#qimage2ndarray): Numpy array <-> Qimage
    6.  [Ilastik](http://www.lfd.uci.edu/~gohlke/pythonlibs/#ilastik)

Starting CellProfiler
---------------------

-   At this point, run <i>python CellProfiler.py</i> from the Microsoft Windows x64 DEBUG build environment command line
    -   You can do this by selecting Windows SDK menu item from your Start Menu and selecting *CMD Shell*. Afterwards, cd to the folder you checked out the the CellProfiler source code. Compile CellProfiler's C and Cython modules using the following command:

` python CellProfiler.py --build-and-exit`

After installation of the Python and the associated packages, double-clicking *CellProfiler.py* will start the GUI.

### A note about Java

CellProfiler determines the location of the JRE in one of two ways:

-   Environment variable - CellProfiler first looks for the environment variable, JAVA\_HOME (see [How to Manage Environment Variables in Windows SP](http://support.microsoft.com/kb/310519), [Environment Variables in Windows XP](http://vlaurie.com/computers2/Articles/environment.htm) and [Environment Variables in Windows Vista and Windows 7](http://vlaurie.com/computers2/Articles/environment-variables-windows-vista-7.htm) for more information). JAVA\_HOME, if present, should hold the name of the folder containing your Java installation.
