==Accessing CellProfiler 2.0 source code==
Download [http://subversion.apache.org/ Subversion] and check out the CellProfiler source code from [https://vc.broadinstitute.org/CellProfiler/ https://vc.broadinstitute.org/CellProfiler/].
==Downloading Python-2.7 32 bit==
Some of CellProfiler's dependencies will not work on 64-bit python; you need to install Python 2.6.x or 2.7.x 32bit (even if you have a 64 bit processor).
If you want, you can remove any old python installations with these commands: (from here [http://stackoverflow.com/questions/3819449/how-to-uninstall-python-2-7-on-a-mac-os-x-10-6-4])

<tt>sudo rm -rf /Library/Frameworks/Python.framework/Versions/2.7</br>
 sudo rm -rf "/Applications/Python 2.7"<br>
 sudo rm /usr/local/bin/python<br></tt>

From [http://python.org/download/ here], choose the 32-bit installer (some dependencies, like wx, may not work with 64-bit yet).  This is the one you want : "Python 2.7.2 Mac OS X 64-bit/32-bit x86-64/i386 Installer (for Mac OS X 10.6 and 10.7)". You may get a postflight error, but python has installed OK.

==Installing XCode 3.2.2==
# First you need XCode 3.2.x installed.
#* get it here: /imaging/analysis/People/afraser/xcode322_2148_developerdvd.dmg
#* or use the employee self service app and download and install XCode 3.2.x (This didn't work for me, even after a reboot. --[[User:Dlogan|Dlogan]] 18:29, 22 July 2011 (UTC))
#* XCode 3.4 WILL NOT WORK
#** Note: My MBP machine came with XCode 4 installed ([[User:Dlogan|Dlogan]] 17:08, 22 July 2011 (UTC)).  I had to uninstall it with this:

<tt>sudo /Developer/Library/uninstall-devtools --mode=all</tt>

==Downloading CellProfiler's libraries and dependencies==
===Using a virtualenv/pip===
# If you don't have easy_install, do the following: 
<tt>
curl -O http://cellprofiler.org/linked_files/CP_VENV_files/setuptools-0.6c11-py2.7.egg <br>
sh setuptools-0.6c11-py2.7.egg<br>
</tt>
# Download the files here (https://github.com/gldnspud/virtualenv-pythonw-osx) and run the script to create pythonw in your ~/venv/bin
#* mv python python_vanilla
#* mv pythonw python 
#* Activate you virtualenv with 
 source activate
# Install wx [http://downloads.sourceforge.net/wxpython/wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg]
copy wxredirect.pth to VENV27/lib/python2.7/site-packages/

wxredirect.pth file contents should be: import site; site.addsitedir('/usr/local/lib/wxPython-2.9.1.1/lib/python2.7/')
# Install pip
 easy_install pip
(note: David had to use sudo /usr/bin/easy_install-2.6 pip)
# Install the rest of the libraries
 sudo pip install Cython==0.12.1
 pip install Decorator
 pip install nose
 pip install numpy
 pip install scipy

'''For scipy, add links to use gcc-4.0, instead of gcc-4.2''' (or higher) http://www.scipy.org/Installing_SciPy/Mac_OS_X

 mkdir ~/gcc_paths
 cd gcc_paths
 ln -s /usr/bin/g++-4.0 g++
 ln -s /usr/bin/g++-4.0 c++

OR do the following:
Set:
 CC = gcc-4.0
 CXX = g++-4.0

Add this to ~/.bash_profile (or something that will add to your PATH)
 # Add gcc paths for SciPy (http://www.scipy.org/Installing_SciPy/Mac_OS_X)
 PATH="~/gcc_paths:${PATH}"
 export PATH
 pip install -e 'svn+http://pylibtiff.googlecode.com/svn/trunk#egg=pylibtiff'
Note that to get SaveImages to work correctly on mac, you need to edit the LD_LIBRARY_PATH to find pylibtiff.
 pip install -f http://downloads.sourceforge.net/project/mysql-python/mysql-python/1.2.3/MySQL-python-1.2.3.tar.gz MySQL

Note that Ray had to do the following to build mysql: [[Building MySQL for the Mac]]<br>

 pip install -f http://dist.repoze.org/ -U PIL
 pip install -f http://downloads.sourceforge.net/project/matplotlib/matplotlib/matplotlib-0.99.1/matplotlib-0.99.1.2.tar.gz matplotlib

'''For matplotlib, we need to fix an issue with Tkinter.'''
Matplotlib looks for a revision number and errors.  David changed the Revision # manually in the Tkinter.py file:
 python
 import Tkinter
 Tkinter.__version__
The revision should say something like  "$Revision: 73770 $", however it probably says simply "$Revision$".
Find the Tkinter,py file with
 help(Tkinter)
and then change the Tkinter.py line with the Revision # to something like that above 

 HDF5_DIR=/usr/local/HDF5-universal pip install h5py
or if this doesn't work, try
 HDF5_DIR=/usr/local/HDF5-universal python setup.py

and finally, last package!!
 pip install -f http://pypi.python.org/packages/source/s/scikits.learn/scikits.learn-0.8.tar.gz scikits.learn

'''Now you need to run the makefile.'''
#Create a file called Makefile in some temp directory and paste in the code from the [[Media:makefile.rtf | Makefile]]. Run 'sudo make' from that temp directory.
libpng and freetype2 already exist under /usr/X11R6. To use them from there, remove them from the makefile below, then add /usr/X11R6/lib/pkgconfig to $PKG_CONFIG_PATH. Run pkg-config --cflags-only-I libpng and pkg-config --cflags-only-I freetype2 to check that pkg-config finds them there.

You need to install Xcode for OS X 10.6, first (please note these [http://cellprofiler.org/wiki/index.php/Building_CellProfiler2.0.app_on_a_Mac#Prereqs prerequisites]).  Make sure you include the 10.4 development libraries and the SDK (basically check all the checkboxes during install).

===Installing each library one at a time (not an option we'd recommend!)===
# [http://sourceforge.net/projects/matplotlib/files MatplotLib]: A Python plotting library for Numpy.
# [http://www.wxpython.org/download.php#binaries WxPython]: A wrapper for the cross-platform GUI API wxWidgets (which is written in C++) for Python 
#: dmg here [http://downloads.sourceforge.net/wxpython/wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg wxPython2.8-osx-unicode-2.8.12.1-universal-py2.7.dmg]
# [http://java.sun.com/javase/downloads/index.jsp Java Development Kit (JDK)]: Used for the [http://www.loci.wisc.edu/software/bio-formats Bioformats] Java library, which enables reading/writing of various image formats. Download the Standard Edition (SE).
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#cython Cython]: Generates C extensions to Python. 
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#mysql-python MySQLdb]: A Python interface to MySQL.  '''If MySQL installs in the wrong place, do the following:''' 
 sudo ln -s /usr/local/mysql-5.1.40-osx10.4-universal/ /usr/local/mysql
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#numpy NumPy]: A Python extension which provides convenient and fast N-dimensional array manipulation. '''Important note:''' You will need to download the NumPy MKL version of the package for compatibility with Scipy.
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#scipy SciPy]:  A library of algorithms and mathematical tools for Python; depends on Numpy.
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#wxPython wx]:provides bindings to the wxWidgets cross-platform toolkit. '''Install wxPython-common first, then wxPython'''
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#pil Python Imaging Library (PIL)]: Adds support for opening, manipulating, and saving many different image file formats in Python.
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#Matplotlib Matplotlib]: A plotting library similar to Matlab's
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#h5py H5py]: for reading and writing HDF5 files.  See the [[HDF5_install_script]].
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#Setuptools Setuptools] for downloading Python packages
# Install optional packages if you want to run [http://www.ilastik.org Ilastik] or use CellProfiler in distributed computing mode
#* Distributed-mode dependencies:
#** [http://www.lfd.uci.edu/~gohlke/pythonlibs/#zope.interface Zope.interface]: Object interfaces for Python
#** [http://www.lfd.uci.edu/~gohlke/pythonlibs/#Twisted Twisted]: An event-driven networking engine
#** Nuageux: Cloud computing package. Use easy_install to install it from the command-line, like this:
#**:<pre>python -m easy_install nuageux</pre>
#* Ilastik dependencies
#**[http://www.lfd.uci.edu/~gohlke/pythonlibs/#Boost.Python Boost.Python]: C++ access from Python
#**[http://www.lfd.uci.edu/~gohlke/pythonlibs/#PyQt PyQt]: UI framework used by Ilastik
#**[http://www.lfd.uci.edu/~gohlke/pythonlibs/#Vigra Vigra]: Imaging library used by Ilastik
#**[http://www.lfd.uci.edu/~gohlke/pythonlibs/#PyOpenGL PyOpenGL]: Python binding of the 3-d OpenGL graphics library
#**[http://www.lfd.uci.edu/~gohlke/pythonlibs/#Qimage2ndarray Qimage2ndarray]: Numpy array <-> Qimage
#**[http://www.lfd.uci.edu/~gohlke/pythonlibs/#Ilastik Ilastik]

==Starting CellProfiler2.0==
You should now be able to navigate to CellProfiler source code directory and run:
 python CellProfiler.py