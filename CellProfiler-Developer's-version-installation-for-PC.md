==Note about Windows 64 Installation== We've developed an unconventional
method for installing the dependencies needed for the Windows 64 version
that seems to be reliable and that has far fewer steps than the
traditional method. You're welcome to try it:
\[https://github.com/CellProfiler/CellProfiler/wiki/Experimental-64-bit-developer-install
Experimental-64-bit-Windows-developer-install\] Afterwards, you will
need to install the javabridge and python-bioformats packages:

    pip install javabridge
    pip install python-bioformats

==Accessing CellProfiler 2.0 Source Code== *To obtain the source code
from our GitHub repository, we recommend using
\[http://windows.github.com/ GitHub for Windows\] (GFW) * After
installing GFW, to clone the CellProfiler GitHub repo, do the following:
\*\* Browse to the CellProfiler
GitHub\[https://github.com/CellProfiler/CellProfiler page\] \*\* Drag
the URL for the repository from your browser onto GFW.\
\*\* It should prompt for the location of the cloned repo. By default,
it will place the repository under
<nowiki>C:\Users&lt;username&gt;\Documents\GitHub</nowiki> (in Windows
7/Vista). If you want to place it elsewhere, you can move the cloned
folder to a location of your choosing. If you select "Open this repo" in
GFW (click on the small right arrow), it will ask for the new location
which you can specify with "Find It".

==Downloading CellProfiler's libraries and dependencies== \* Download
and install packages for '''\[http://www.python.org/download/ Python
2.7\]''' on your machine (find the latest version less than 3.0, as 3.0+
is not yet supported). \*\* When installing, it's a good idea to enable
the "Add python to path" option \* You need a Microsoft Compiler
installed. It is recommended to obtain and install the free-of-charge
\[http://www.microsoft.com/en-us/download/details.aspx?displaylang=en&id=11310
Microsoft Windows SDK\] for Windows Server 2008 and .NET Framework 3.5.
Note that the newer Windows SDK for Windows 7 is not yet supported.
Using Visual Studio 2008 Professional might work as well. \*\* When
selecting options to install, make sure that "Windows Headers and
Libraries" and "Visual C++ Compilers" under "Developer Tools" are
checked. \*\* Once installed, set the system environment variables
DISTUTILS\_USE\_SDK and MSSdk to 1 (see
\[http://docs.python.org/distutils/apiref.html\#module-distutils.msvccompiler
here\] for details). If they are not present, create them. \* Install
Microsoft Visual Studio. You can get the free Express version from
\[http://www.visualstudio.com/en-us/products/visual-studio-express-vs.aspx
here\] \* Install \[http://www.java.com/en/download/index.jsp Java\] and
the \[http://www.oracle.com/technetwork/java/javase/downloads/index.html
Java Development Kit\]

-   Install pip. Note that if you installed Python version 2.7.9 and up,
    pip is already installed with Python.
-   For each of the packages listed below, pip install them offline by:
    \*\* Open the Windows SDK Command Prompt (under Start Menu &gt; All
    Programs &gt; Microsoft Windows SDK) \*\* cd to where you've
    downloaded the .whl package \*\* Type <code>pip install
    <package-name>.whl</code>
-   Obtain the following packages from this
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/ site\] *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#cython Cython\]:
    Generates C extensions to Python. *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#mysql-python
    MySQLdb\]: A Python interface to MySQL *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#numpy NumPy\]: A
    Python extension which provides convenient and fast N-dimensional
    array manipulation. '''Important note:''' You will need to download
    the NumPy MKL version of the package for compatibility with Scipy.
    *\# \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#scipy SciPy\]: A
    library of algorithms and mathematical tools for Python; depends
    on Numpy. *\# wx:provides bindings to the wxWidgets
    cross-platform toolkit. *\#: The .whl from the pythonlibs site don't
    seem to work with CellProfiler, so get wx from
    \[http://cellprofiler.org/linked\_files/pythonlibs/wxPython-2.8.12.1.win-amd64-py2.7.exe
    here\] and wx-common from
    \[http://cellprofiler.org/linked\_files/pythonlibs/wxPython-common-2.8.12.1.win-amd64-py2.7.exe here\].
    *\#: '''Important note:''' Install wxPython-common first, then
    wxPython *\# \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#pillow
    Python Imaging Library (Pillow, not PIL)\]: Adds support for
    opening, manipulating, and saving many different image file formats
    in Python. *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#matplotlib
    Matplotlib\]: A plotting library similar to MATLAB *\#\*
    '''Important note:''' Make sure to '''pip install Numpy before
    Matplotlib''', as pip installing Matplotlib first will attempt to
    download and install the wrong version of numpy. *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#h5py H5py\]: for
    reading and writing HDF5 files *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#setuptools
    Setuptools\] for downloading Python packages \*\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#pyzmq ZMQ\]
    Inter-process communication for multiprocessing mode.
-   The following packages should be pip installed from their online
    source, rather than offline *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#pyreadline
    pyreadline\] required by the PDB module - tools for unix-style
    single-line editing (deprecated) *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#javabridge
    javabridge\] Our Python / Java bridge via the JVM \*\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#bioformats
    python-bioformats\] Our connector to the OME Bio-Formats Java
    library </br>
-   (OPTONAL) Install these packages if you want to run
    \[http://www.ilastik.org Ilastik\] *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#boost.python
    Boost.Python\]: C++ access from Python *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#pyq PyQt\]: UI
    framework used by Ilastik *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#vigra Vigra\]:
    Imaging library used by Ilastik *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#pyopengl PyOpenGL\]:
    Python binding of the 3-d OpenGL graphics library *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#qimage2ndarray
    Qimage2ndarray\]: Numpy array &lt;-&gt; Qimage *\#
    \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#ilastik Ilastik\]

==Starting CellProfiler== \* At this point, run <i>python
CellProfiler.py</i> from the Microsoft Windows x64 DEBUG build
environment command line \*\* You can do this by selecting Windows SDK
menu item from your Start Menu and selecting ''CMD Shell''. Afterwards,
cd to the folder you checked out the the CellProfiler source code.
Compile CellProfiler's C and Cython modules using the following command:

python CellProfiler.py --build-and-exit

After installation of the Python and the associated packages,
double-clicking ''CellProfiler.py'' will start the GUI. === A note about
Java === CellProfiler determines the location of the JRE in one of two
ways:

-   Environment variable - CellProfiler first looks for the environment
    variable, JAVA\_HOME (see \[http://support.microsoft.com/kb/310519
    How to Manage Environment Variables in Windows SP\],
    \[http://vlaurie.com/computers2/Articles/environment.htm Environment
    Variables in Windows XP\] and
    \[http://vlaurie.com/computers2/Articles/environment-variables-windows-vista-7.htm
    Environment Variables in Windows Vista and Windows 7\] for
    more information). JAVA\_HOME, if present, should hold the name of
    the folder containing your Java installation.

