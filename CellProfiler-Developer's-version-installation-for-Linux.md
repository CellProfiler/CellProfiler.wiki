== CellProfiler 2.0 for Batch processing ==
There is a discussion in the forum about [http://cellprofiler.org/forum/viewtopic.php?f=18&t=951 using CP2.0 for batch processing], from where much of the following section originates.
A similar approach using pip/virtualenv is probably the easiest way to get many of the required python libraries.

Note that with CellProfiler 2, there is no need for a separate CPCluster anymore. See the command line options for CellProfiler.py to invoke it in (headless) batch mode for cluster operation.

== Option 1: Using the makefile ==

These instructions will compile and install CellProfiler into a specific directory. If you are looking for an installation on your Linux desktop computer, you might prefer the instructions in the next section.

To fully automatically download, compile and install all prerequisites from scratch, you can use the supplied "Makefile.CP2" from CellProfiler Subversion. It will install almost all prerequisites that are not to be expected in Linux Standard Base installation, except for Java. Start with creating an empty build directory and fetching the Makefile.CP2 alone:

  svn export https://svn.broadinstitute.org/CellProfiler/trunk/CellProfiler/Makefile.CP2

In the most simple case, the following invocation will download all required packages to this directory, and compile and install CellProfiler 2 trunk version into the directory specified with PREFIX:

  make -f Makefile.CP2 PREFIX="${HOME}/usr/cp2"

If you are missing development files for the GTK toolkit, you can compile and install GTK with the same Makefile.CP2 by explicitly specifying the "gtk" target:

  make -f Makefile.CP2 PREFIX="${HOME}/usr/cp2" gtk all

Several options are available to be set on make invocation, by overriding one or more of the following variables:
<tt> PREFIX="/path/to/installation/destination"<br>

 TMPDIR="/path/to/temporary/compile/files"<br>

 SRCDIR="/path/to/downloaded/source/files"<br>
 CELLPROFILER_CO_ARGS="-r[revision]"</tt><br>
<pre> PREFIX="/path/to/installation/destination"<br>
 TMPDIR="/path/to/temporary/compile/files"<br>
 SRCDIR="/path/to/downloaded/source/files"<br>
 CELLPROFILER_CO_ARGS="-r[revision]"</pre><br>
So a rather complete example that requires about 2GB of temporary storage in "/tmp/$USER" would be the following:

  make -f Makefile.CP2 PREFIX="${HOME}/usr/cp2" TMPDIR="/tmp/$USER" CELLPROFILER_CO_ARGS="-rHEAD" gtk all

After installation, you will want to export the paths to CellProfiler, its library dependencies, and to Java in your environment. For an installation PREFIX="${HOME}/usr/cp2", the following should be entered into your shells startup scripts (i.e. into $HOME/.bashrc):

  # python-2.5 and other CP2 prerequisites
  export  PATH="$HOME/usr/cp2/bin:${PATH}"
  export  LD_LIBRARY_PATH="$HOME/usr/cp2/lib:$HOME/usr/cp2/lib/mysql:$HOME/usr/cp2/lib64:${LD_LIBRARY_PATH}"
  export  PYTHONPATH="$HOME/usr/cp2/lib/python2.5/site-packages:${PYTHONPATH}"
  # OpenJDK 1.6 for 64bit (this will depend on your Java installation!)
  export  JAVA_HOME="/usr/lib/jvm/java-6-openjdk"
  export  PATH="$JAVA_HOME/bin:${PATH}"
  export  LD_LIBRARY_PATH="${JAVA_HOME}/jre/lib/amd64:${JAVA_HOME}/jre/lib/amd64/server:${LD_LIBRARY_PATH}"

You can then start CellProfiler by invoking python in the PREFIX directory:

  cd "$HOME/usr/cp2/CellProfiler/"
  python CellProfiler.py

Ilastik (www.ilastik.org) is a pixel-based classifier that is integrated into CellProfiler through the ClassifyPixels module. You can run Ilastik itself using the following command line:

  python -m ilastik.ilastikMain

== Option 2: Install all the individual libraries and dependencies ==
CellProfiler 2.0 requires that you install the following:
# [http://matplotlib.sourceforge.net/ MatplotLib]: A Python plotting library for Numpy.
# [http://www.wxpython.org/ WxPython]: A wrapper for the cross-platform GUI API wxWidgets (which is written in C++) for Python 
# [http://www.oracle.com/technetwork/java/javase/downloads/index.html Java Development Kit]
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#cython Cython]: Generates C extensions to Python. 
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#mysql-python MySQLdb]: A Python interface to MySQL
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#numpy NumPy]: A Python extension which provides convenient and fast N-dimensional array manipulation. '''Important note:''' You will need to download the NumPy MKL version of the package for compatibility with Scipy.
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#scipy SciPy]:  A library of algorithms and mathematical tools for Python; depends on Numpy.
# [http://www.lfd.uci.edu/~gohlke/pythonlibs/#wxPython wx]:provides bindings to the wxWidgets cross-platform toolkit. '''Install wxPython-common first, then wxPython'''


This is one user's log of getting CP running on Ubuntu 9.10 (note that much of step 9 could be handed via pip/virtualenv, instead):<br> 
1 - Install Ubuntu 9.10 Karmic amd64
<br> 2 - Change /etc/apt/sources.list (see below) (must use sudo to change)
<br> 3 - Now, update the packages from sources:
       $ sudo aptitude update
4 - Update the system:
       $ sudo aptitude dist-upgrade
<br> 5 - Install C/C++ and make packages:
       $ sudo aptitude install build-essential
<br> 6 - Install svn client:
       $ sudo aptitude install subversion
<br> 7 - Get CellProfiler:
       $ svn co https://svnrepos.broadinstitute.org/CellProfiler/trunk/CellProfiler/ <CellProfiler path location>/CellProfiler
<br> 8 - Install and configure Java:
       $ sudo aptitude install java-package sun-java6-bin sun-java6-demo sun-java6-fonts sun-java6-jdk sun-java6-jre sun-java6-plugin sun-java6-source
       $ sudo echo "JAVA_HOME="/usr/lib/jvm/java-6-sun"" >> /etc/environment
       $ sudo echo "LD_LIBRARY_PATH=/usr/lib/jvm/java-6-sun/jre/lib/amd64/server" >> /etc/bash.bashrc
       $ sudo echo "export LD_LIBRARY_PATH" >> /etc/bash.bashrc
<br> 9 - Install Cython, numpy, scipy, setuptools, numeric, matplotlib, wxgtk, decorator, mysql, nose and development librarys for Python 
       $ sudo aptitude install cython python-numpy python-scipy python-setuptools python-numeric python-matplotlib python-wxgtk2.8 python-decorator python-mysqldb python-nose python-dev
<br> 10 - Restart system
<br> 11 - Running CellProfiler:
        $ cd <CellProfiler path location>/CellProfiler
        $ python CellProfiler.py
  
  ==========================================
  == /etc/apt/sources.list 
  ==========================================
  deb http://archive.ubuntu.com/ubuntu/ karmic main restricted
  deb-src http://archive.ubuntu.com/ubuntu/ karmic restricted main multiverse universe
  deb http://archive.ubuntu.com/ubuntu/ karmic-updates main restricted
  deb-src http://archive.ubuntu.com/ubuntu/ karmic-updates restricted main multiverse universe
  deb http://archive.ubuntu.com/ubuntu/ karmic universe
  deb http://archive.ubuntu.com/ubuntu/ karmic-updates universe
  deb http://archive.ubuntu.com/ubuntu/ karmic multiverse
  deb http://archive.ubuntu.com/ubuntu/ karmic-updates multiverse
  deb http://archive.canonical.com/ubuntu karmic partner
  deb-src http://archive.canonical.com/ubuntu karmic partner
  deb http://archive.ubuntu.com/ubuntu/ karmic-security main restricted
  deb-src http://archive.ubuntu.com/ubuntu/ karmic-security restricted main multiverse universe
  deb http://archive.ubuntu.com/ubuntu/ karmic-security universe
  deb http://archive.ubuntu.com/ubuntu/ karmic-security multiverse

== Potential Pitfalls ==

The supplied Makefile for CP2 prerequisites tries to check for many known error conditions upon invocation. However, compilation on Unix is a complex thing, and certain errors can occur. Here is a list of potential pitfalls and a workaround (if known):

* The ATLAS library is a beast to compile. It benefits from a recent c/c++ compiler, best is gcc-4.4 or better. It also requires a fortran compiler, with gfortran preferred. gfortran should be in the same version as gcc, so again gfortran-4.4 or better. If g77 is also installed on the same machine, strange linker problems can arise. Ideally, remove g77. For more details, see http://math-atlas.sourceforge.net/errata.html and http://www.scipy.org/Installing_SciPy/BuildingGeneral
* during ATLAS library compilation, ATLAS performs code efficiency checks. These checks can only provide optimal results, if "frequency scaling" is disabled on the CPU, and no other load-intense processes are running. Ideally, you should compile on an empty cluster node with CPU frequency scaling disabled (see "cpufreq-selector").
* CentOS 5 has a gcc-compiler that is known to be buggy, and that leads to a linker error. Use a more recent gcc compiler on CentOS 5.
* When using a newer GCC compiler, it is not sufficient to set the CC and CPP variables. Instead, add the GCC "bin" directory to your PATH variable, and GCC's "lib" directory to your LD_LIBRARY_PATH variable. Make sure, when you call "gcc --version" from the command line, the correct gcc version is used. We can provide a Makefile for a very recent gcc installation as well, if required!
* For wxWidgets (the GUI toolkit), a GTK installation is highly preferred over the native X11 toolkit. Without GTK, wxWidgets will look very bad and might have limited functionality. If the Unix you are compiling on does not provide GTK, you can compile it from the supplied Makefile using "make gtk". This, again, requires several X11 development packages to be available - but is out of the scope of this document (sorry).
* CellProfiler 2 has an excellent Java bridge. To make this Java bridge available, a recent Java is required (openJDK6 or Sun JDK6 both seem to work). It is recommended to set the JAVA_HOME variable, in order for python to select the correct (newest) java. Also, add JAVA_HOME to your PATH and LD_LIBRARY_PATH variable.
* Java is not downloaded or installed automatically. Please download and unpack it yourself, and adjust your JAVA_HOME variable accordingly.