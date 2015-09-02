<b>NOTE</b> Please try the [standard Mac install instructions](Cellprofiler-developer's-version-installation-for-Mac "wikilink") first!

Experimental or cumbersome stuff
================================

Installing dependencies one at a time
-------------------------------------

1.  [MatplotLib](http://sourceforge.net/projects/matplotlib/files): A Python plotting library for Numpy.
2.  [WxPython](http://www.wxpython.org/download.php#binaries): A wrapper for the cross-platform GUI API wxWidgets (which is written in C++) for Python
      
    dmg here [wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg](http://downloads.sourceforge.net/wxpython/wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg)

3.  [Java Development Kit (JDK)](http://java.sun.com/javase/downloads/index.jsp): Used for the [Bioformats](http://www.loci.wisc.edu/software/bio-formats) Java library, which enables reading/writing of various image formats. Download the Standard Edition (SE).
4.  [Cython](http://www.lfd.uci.edu/~gohlke/pythonlibs/#cython): Generates C extensions to Python.
5.  [MySQLdb](http://www.lfd.uci.edu/~gohlke/pythonlibs/#mysql-python): A Python interface to MySQL. **If MySQL installs in the wrong place, do the following:**
    ` sudo ln -s /usr/local/mysql-5.1.40-osx10.4-universal/ /usr/local/mysql`
6.  [NumPy](http://www.lfd.uci.edu/~gohlke/pythonlibs/#numpy): A Python extension which provides convenient and fast N-dimensional array manipulation. **Important note:** You will need to download the NumPy MKL version of the package for compatibility with Scipy.
7.  [SciPy](http://www.lfd.uci.edu/~gohlke/pythonlibs/#scipy): A library of algorithms and mathematical tools for Python; depends on Numpy.
8.  [wx](http://www.lfd.uci.edu/~gohlke/pythonlibs/#wxPython):provides bindings to the wxWidgets cross-platform toolkit. **Install wxPython-common first, then wxPython**
9.  [Python Imaging Library (PIL)](http://www.lfd.uci.edu/~gohlke/pythonlibs/#pil): Adds support for opening, manipulating, and saving many different image file formats in Python.
10. [Matplotlib](http://www.lfd.uci.edu/~gohlke/pythonlibs/#Matplotlib): A plotting library similar to Matlab's
11. [H5py](http://www.lfd.uci.edu/~gohlke/pythonlibs/#h5py): for reading and writing HDF5 files. See the [HDF5\_install\_script](HDF5_install_script "wikilink").
    -   Please see this user's experience if you have trouble with h5py installation here: [1](http://www.cellprofiler.org/forum/viewtopic.php?f=14&t=3689#p10513)

12. [Setuptools](http://www.lfd.uci.edu/~gohlke/pythonlibs/#Setuptools) for downloading Python packages
13. Install optional packages if you want to run [Ilastik](http://www.ilastik.org) or use CellProfiler in distributed computing mode
    -   Distributed-mode dependencies:
        -   [Zope.interface](http://www.lfd.uci.edu/~gohlke/pythonlibs/#zope.interface): Object interfaces for Python
        -   [Twisted](http://www.lfd.uci.edu/~gohlke/pythonlibs/#Twisted): An event-driven networking engine
        -   Nuageux: Cloud computing package. Use easy\_install to install it from the command-line, like this:
              
            `python -m easy_install nuageux`
    -   Ilastik dependencies
        -   [Boost.Python](http://www.lfd.uci.edu/~gohlke/pythonlibs/#Boost.Python): C++ access from Python
        -   [PyQt](http://www.lfd.uci.edu/~gohlke/pythonlibs/#PyQt): UI framework used by Ilastik
        -   [Vigra](http://www.lfd.uci.edu/~gohlke/pythonlibs/#Vigra): Imaging library used by Ilastik
        -   [PyOpenGL](http://www.lfd.uci.edu/~gohlke/pythonlibs/#PyOpenGL): Python binding of the 3-d OpenGL graphics library
        -   [Qimage2ndarray](http://www.lfd.uci.edu/~gohlke/pythonlibs/#Qimage2ndarray): Numpy array <-> Qimage
        -   [Ilastik](http://www.lfd.uci.edu/~gohlke/pythonlibs/#Ilastik)

All-homebrew method
-------------------

NOTE: This All-homebrew method didn't work for me on my 10.9 MBP on 2014\_08\_01, though the [standard instructions](https://github.com/CellProfiler/CellProfiler/wiki/Cellprofiler-developer's-version-installation-for-Mac) did work.

-   Install appropriate version of Xcode (see above), as well as its command-line tools
-   Install Homebrew
    -   Note: If you are running Mountain Lion (OS 10.8), there is a CPhomebrew branch for this version: <https://github.com/CellProfiler/homebrew/tree/mountain-lion>
-   Install some software via homebrew

`brew install git gfortran mysql homebrew/science/hdf5 jpeg libtiff`

-   -   Note: Because of issues with hdf5, I had to break the above command up into

`brew install git gfortran mysql jpeg libtiff`
`brew tap homebrew/science`
`brew install hdf5 `

-   Install 32-bit and 64-bit version of python

`brew install python --universal --framework`
`export PATH=/usr/local/share/python:$PATH`
`easy_install pip`

(Note: I had to use 'sudo easy\_install pip')

`pip install virtualenv`

-   Make a virtualenv

`virtualenv -p /usr/local/bin/python ~/local`
`git clone `[`https://github.com/ljosa/virtualenv-pythonw-osx`](https://github.com/ljosa/virtualenv-pythonw-osx)
`python virtualenv-pythonw-osx/install_pythonw.py ~/local`
`. ~/local/bin/activate`

-   Install wxPython via homebrew

`brew edit wxmac # set INSTALL_MULTIVERSION = 1 instead of 0`
`brew install wxmac --python`

-   Install other python libraries

`pip install numpy`
`pip install PIL`
`pip install scipy`
`pip install git+https://github.com/matplotlib/matplotlib.git`

-   Install CellProfiler Analyst and start it

`git clone git@github.com:CellProfiler/CellProfiler-Analyst.git`
`arch -i386 pythonw CellProfiler-Analyst/cpa/cpa.py`
