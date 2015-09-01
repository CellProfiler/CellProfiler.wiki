<b>NOTE</b> Please try the
\[\[Cellprofiler-developer's-version-installation-for-Mac|standard Mac
install instructions\]\] first!

= Experimental or cumbersome stuff =

== Installing dependencies one at a time ==

\[http://sourceforge.net/projects/matplotlib/files MatplotLib\]: A Python plotting library for Numpy.
=====================================================================================================

\[http://www.wxpython.org/download.php\#binaries WxPython\]: A wrapper for the cross-platform GUI API wxWidgets (which is written in C++) for Python
====================================================================================================================================================

: dmg here \[http://downloads.sourceforge.net/wxpython/wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg\]
==================================================================================================================================================================

\[http://java.sun.com/javase/downloads/index.jsp Java Development Kit (JDK)\]: Used for the \[http://www.loci.wisc.edu/software/bio-formats Bioformats\] Java library, which enables reading/writing of various image formats. Download the Standard Edition (SE).
==================================================================================================================================================================================================================================================================

\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#cython Cython\]: Generates C extensions to Python.
=================================================================================================

\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#mysql-python MySQLdb\]: A Python interface to MySQL. '''If MySQL installs in the wrong place, do the following:''' <br><tt> sudo ln -s /usr/local/mysql-5.1.40-osx10.4-universal/ /usr/local/mysql</tt>
======================================================================================================================================================================================================================================================

\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#numpy NumPy\]: A Python extension which provides convenient and fast N-dimensional array manipulation. '''Important note:''' You will need to download the NumPy MKL version of the package for compatibility with Scipy.
========================================================================================================================================================================================================================================================================

\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#scipy SciPy\]: A library of algorithms and mathematical tools for Python; depends on Numpy.
==========================================================================================================================================

\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#wxPython wx\]:provides bindings to the wxWidgets cross-platform toolkit. '''Install wxPython-common first, then wxPython'''
==========================================================================================================================================================================

\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#pil Python Imaging Library (PIL)\]: Adds support for opening, manipulating, and saving many different image file formats in Python.
==================================================================================================================================================================================

\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#Matplotlib Matplotlib\]: A plotting library similar to Matlab's
==============================================================================================================

\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#h5py H5py\]: for reading and writing HDF5 files. See the \[\[HDF5\_install\_script\]\].
======================================================================================================================================

\* Please see this user's experience if you have trouble with h5py installation here: \[http://www.cellprofiler.org/forum/viewtopic.php?f=14&t=3689\#p10513\]
=============================================================================================================================================================

\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#Setuptools Setuptools\] for downloading Python packages
======================================================================================================

Install optional packages if you want to run \[http://www.ilastik.org Ilastik\] or use CellProfiler in distributed computing mode
=================================================================================================================================

\* Distributed-mode dependencies:
=================================

\*\* \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#zope.interface Zope.interface\]: Object interfaces for Python
=================================================================================================================

\*\* \[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#Twisted Twisted\]: An event-driven networking engine
========================================================================================================

\*\* Nuageux: Cloud computing package. Use easy\_install to install it from the command-line, like this:
========================================================================================================

**:<tt>python -m easy\_install nuageux</tt> \#\* Ilastik dependencies \#**\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#Boost.Python Boost.Python\]: C++ access from Python
============================================================================================================================================================================

**\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#PyQt PyQt\]: UI framework used by Ilastik \#**\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#Vigra Vigra\]: Imaging library used by Ilastik
============================================================================================================================================================================================

**\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#PyOpenGL PyOpenGL\]: Python binding of the 3-d OpenGL graphics library \#**\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#Qimage2ndarray Qimage2ndarray\]: Numpy array &lt;-&gt; Qimage
========================================================================================================================================================================================================================================

\*\*\[http://www.lfd.uci.edu/\~gohlke/pythonlibs/\#Ilastik Ilastik\]
====================================================================

== All-homebrew method == NOTE: This All-homebrew method didn't work for
me on my 10.9 MBP on 2014\_08\_01, though the
\[https://github.com/CellProfiler/CellProfiler/wiki/Cellprofiler-developer's-version-installation-for-Mac
standard instructions\] did work. \* Install appropriate version of
Xcode (see above), as well as its command-line tools \* Install Homebrew
\*\* Note: If you are running Mountain Lion (OS 10.8), there is a
CPhomebrew branch for this version:
https://github.com/CellProfiler/homebrew/tree/mountain-lion \* Install
some software via homebrew brew install git gfortran mysql
homebrew/science/hdf5 jpeg libtiff \*\* Note: Because of issues with
hdf5, I had to break the above command up into brew install git gfortran
mysql jpeg libtiff brew tap homebrew/science brew install hdf5 \*
Install 32-bit and 64-bit version of python brew install python
--universal --framework export PATH=/usr/local/share/python:\$PATH
easy\_install pip (Note: I had to use 'sudo easy\_install pip') pip
install virtualenv \* Make a virtualenv virtualenv -p
/usr/local/bin/python \~/local git clone
https://github.com/ljosa/virtualenv-pythonw-osx python
virtualenv-pythonw-osx/install\_pythonw.py \~/local .
\~/local/bin/activate \* Install wxPython via homebrew brew edit wxmac
\# set INSTALL\_MULTIVERSION = 1 instead of 0 brew install wxmac
--python \* Install other python libraries pip install numpy pip install
PIL pip install scipy pip install
git+https://github.com/matplotlib/matplotlib.git \* Install CellProfiler
Analyst and start it git clone
git@github.com:CellProfiler/CellProfiler-Analyst.git arch -i386 pythonw
CellProfiler-Analyst/cpa/cpa.py
