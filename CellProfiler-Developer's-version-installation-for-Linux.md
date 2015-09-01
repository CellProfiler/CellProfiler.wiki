== Install Compiled Linux CP for CentOS, using yum== Note: Unless you
really need the Developer's Version of CellProfiler, the easiest way to
get Linux CP running (on CentOS at least) is the compiled version.
Instructions are here: http://cellprofiler.org/linux.shtml

== Ubuntu 14 == As detailed here
(http://cellprofiler.org/forum/viewtopic.php?f=14&t=3797\#p12106), this
has worked for Ubuntu 14:

      apt-get install -y git python-h5py python-zmq python-matplotlib cython openjdk-7-jdk python-wxgtk2.8 python-scipy python-mysqldb python-vigra<br>
      export JAVA_HOME=/usr/lib/jvm/java-7-openjdk-amd64<br>
      export LD_LIBRARY_PATH=/usr/lib/jvm/java-7-openjdk-amd64/jre/lib/amd64/server:/usr/lib/jvm/java-7-openjdk-amd64:/usr/lib/jvm/java-7-openjdk-amd64/include<br>
      git clone https://github.com/CellProfiler/CellProfiler.git<br>
      cd CellProfiler/<br>
      git checkout 2.1.1<br>
      python CellProfiler.py<br>

== CellProfiler 2.0 for Batch processing == There is a discussion in the
forum about \[http://cellprofiler.org/forum/viewtopic.php?f=18&t=951
using CP2.0 for batch processing\], from where much of the following
section originates. A similar approach using pip/virtualenv is probably
the easiest way to get many of the required python libraries.

Note that with CellProfiler 2, there is no need for a separate CPCluster
anymore. See the command line options for CellProfiler.py to invoke it
in (headless) batch mode for cluster operation.

== Option 1: Using the makefile ==

These instructions will compile and install CellProfiler into a specific
directory. If you are looking for an installation on your Linux desktop
computer, you might prefer the instructions in the next section.

To fully automatically download, compile and install all prerequisites
from scratch, you can use the supplied "Makefile.CP2" in the root
directory. It will install almost all prerequisites that are not to be
expected in Linux Standard Base installation, except for Java (but look
at https://github.com/CellProfiler/CellProfiler-build for the complete
list of dependencies).

In the most simple case, the following invocation will download all
required packages to this directory, and compile and install
CellProfiler 2 trunk version into the directory specified with PREFIX:

    export PREFIX="${HOME}/usr/cp2"
    export GITHOME=$PREFIX/src/CellProfiler
    mkdir -p $PREFIX/src
    git clone https://github.com/CellProfiler/CellProfiler $GITHOME
    cd $GITHOME
    make -f Makefile.CP2 PREFIX="${PREFIX}"

More options are available and are documented within the header of the
makefile itself.

After installation, you will want to export the paths to CellProfiler,
its library dependencies, and to Java in your environment. For an
installation PREFIX="\${HOME}/usr/cp2", the following should be entered
into your shells startup scripts (i.e. into \$HOME/.bashrc):

      # python and other CP2 prerequisites<br>
      export  PATH="$HOME/usr/cp2/bin:${PATH}"<br>
      export  LD_LIBRARY_PATH="$HOME/usr/cp2/lib:$HOME/usr/cp2/lib/mysql:$HOME/usr/cp2/lib64:${LD_LIBRARY_PATH}"<br>
      # OpenJDK 1.6 for 64bit (this will depend on your Java installation!)<br>
      export  JAVA_HOME="/usr/lib/jvm/java-6-openjdk"<br>
      export  PATH="$JAVA_HOME/bin:${PATH}"<br>
      export  LD_LIBRARY_PATH="${JAVA_HOME}/jre/lib/amd64:${JAVA_HOME}/jre/lib/amd64/server:${LD_LIBRARY_PATH}"<br>

You can then start CellProfiler by invoking python in the PREFIX
directory:

<tt>cd "\$HOME/usr/cp2/CellProfiler/"<br> python CellProfiler.py
--do-not-build --do-not-fetch<br> </tt>

Ilastik (www.ilastik.org) is a pixel-based classifier that is integrated
into CellProfiler through the ClassifyPixels module. You can run Ilastik
itself using the following command line:

<tt>python -m ilastik.ilastikMain</tt>

== Option 2: Install all the individual libraries and dependencies ==
CellProfiler 2.0 requires that you install the following: \#
\[http://matplotlib.sourceforge.net/ MatplotLib\]: A Python plotting
library for Numpy. \# \[http://www.wxpython.org/ WxPython\]: A wrapper
for the cross-platform GUI API wxWidgets (which is written in C++) for
Python \#
\[http://www.oracle.com/technetwork/java/javase/downloads/index.html
Java Development Kit\] \# \[http://cython.org/ Cython\]: Generates C
extensions to Python. \# \[http://sourceforge.net/projects/mysql-python/
MySQLdb\]: A Python interface to MySQL \# \[http://www.numpy.org/
NumPy\]: A Python extension which provides convenient and fast
N-dimensional array manipulation. '''Important note:''' You will need to
download the NumPy MKL version of the package for compatibility with
Scipy. \# \[http://www.scipy.org/ SciPy\]: A library of algorithms and
mathematical tools for Python; depends on Numpy. \#
\[http://zeromq.github.io/pyzmq/ ZMQ\] Inter-process communication for
multiprocessing mode. \# \[http://www.h5py.org/ H5py\]: For reading and
writing HDF5 files

This is one user's log of getting CP running on Ubuntu 9.10 (note that
much of step 9 could be handed via pip/virtualenv, instead):<br> 1 -
Install Ubuntu 9.10 Karmic amd64 <br> 2 - Change /etc/apt/sources.list
(see below) (must use sudo to change) <br> 3 - Now, update the packages
from sources:

<tt>\$ sudo aptitude update</tt>

4 - Update the system:

<tt>\$ sudo aptitude dist-upgrade</tt>

<br> 5 - Install C/C++ and make packages:

<tt>\$ sudo aptitude install build-essential</tt>

<br> 6 - Install svn client:

<tt>\$ sudo aptitude install subversion</tt>

<br> 7 - Get CellProfiler:

<tt>\$ svn co https://github.com/CellProfiler/CellProfiler.git/trunk/
{CellProfiler path location}/CellProfiler</tt>

<br> 8 - Install and configure Java:

<tt>\$ sudo aptitude install java-package sun-java6-bin sun-java6-demo
sun-java6-fonts sun-java6-jdk sun-java6-jre sun-java6-plugin
sun-java6-source<br> \$ sudo echo "JAVA\_HOME="/usr/lib/jvm/java-6-sun""
&gt;&gt; /etc/environment<br> \$ sudo echo
"LD\_LIBRARY\_PATH=/usr/lib/jvm/java-6-sun/jre/lib/amd64/server"
&gt;&gt; /etc/bash.bashrc<br> \$ sudo echo "export LD\_LIBRARY\_PATH"
&gt;&gt; /etc/bash.bashrc<br></tt>

<br> 9 - Install Cython, numpy, scipy, setuptools, numeric, matplotlib,
wxgtk, decorator, mysql, nose, zmq, h5py and development libraries for
Python

<tt>\$ sudo aptitude install cython python-numpy python-scipy
python-setuptools python-numeric python-matplotlib python-wxgtk2.8
python-decorator python-mysqldb python-nose python-dev python-h5py
hdf5-helpers libhdf5-dev libjpeg8-dev libpgm-5.1-0 libzmq1
python-zmq</tt>

<br> 10 - Restart system <br> 11 - Running CellProfiler: <tt>\$ cd
{CellProfiler path location}/CellProfiler<br> \$ python
CellProfiler.py<br>

==========================================<br> == /etc/apt/sources.list
<br> ==========================================<br> deb
http://archive.ubuntu.com/ubuntu/ karmic main restricted<br> deb-src
http://archive.ubuntu.com/ubuntu/ karmic restricted main multiverse
universe<br> deb http://archive.ubuntu.com/ubuntu/ karmic-updates main
restricted<br> deb-src http://archive.ubuntu.com/ubuntu/ karmic-updates
restricted main multiverse universe<br> deb
http://archive.ubuntu.com/ubuntu/ karmic universe<br> deb
http://archive.ubuntu.com/ubuntu/ karmic-updates universe<br> deb
http://archive.ubuntu.com/ubuntu/ karmic multiverse<br> deb
http://archive.ubuntu.com/ubuntu/ karmic-updates multiverse<br> deb
http://archive.canonical.com/ubuntu karmic partner<br> deb-src
http://archive.canonical.com/ubuntu karmic partner<br> deb
http://archive.ubuntu.com/ubuntu/ karmic-security main restricted<br>
deb-src http://archive.ubuntu.com/ubuntu/ karmic-security restricted
main multiverse universe<br> deb http://archive.ubuntu.com/ubuntu/
karmic-security universe<br> deb http://archive.ubuntu.com/ubuntu/
karmic-security multiverse<br> </tt> == Potential Pitfalls ==

The supplied Makefile for CP2 prerequisites tries to check for many
known error conditions upon invocation. However, compilation on Unix is
a complex thing, and certain errors can occur. Here is a list of
potential pitfalls and a workaround (if known):

-   The ATLAS library is a beast to compile. It benefits from a recent
    c/c++ compiler, best is gcc-4.4 or better. It also requires a
    fortran compiler, with gfortran preferred. gfortran should be in the
    same version as gcc, so again gfortran-4.4 or better. If g77 is also
    installed on the same machine, strange linker problems can arise.
    Ideally, remove g77. For more details, see
    http://math-atlas.sourceforge.net/errata.html and
    http://www.scipy.org/Installing\_SciPy/BuildingGeneral
-   during ATLAS library compilation, ATLAS performs code
    efficiency checks. These checks can only provide optimal results, if
    "frequency scaling" is disabled on the CPU, and no other
    load-intense processes are running. Ideally, you should compile on
    an empty cluster node with CPU frequency scaling disabled
    (see "cpufreq-selector").
-   CentOS 5 has a gcc-compiler that is known to be buggy, and that
    leads to a linker error. Use a more recent gcc compiler on CentOS 5.
-   When using a newer GCC compiler, it is not sufficient to set the CC
    and CPP variables. Instead, add the GCC "bin" directory to your PATH
    variable, and GCC's "lib" directory to your
    LD\_LIBRARY\_PATH variable. Make sure, when you call "gcc --version"
    from the command line, the correct gcc version is used. We can
    provide a Makefile for a very recent gcc installation as well, if
    required!
-   For wxWidgets (the GUI toolkit), a GTK installation is highly
    preferred over the native X11 toolkit. Without GTK, wxWidgets will
    look very bad and might have limited functionality. If the Unix you
    are compiling on does not provide GTK, you can compile it from the
    supplied Makefile using "make gtk". This, again, requires several
    X11 development packages to be available - but is out of the scope
    of this document (sorry).
-   CellProfiler 2 has an excellent Java bridge. To make this Java
    bridge available, a recent Java is required (openJDK6 or Sun JDK6
    both seem to work). It is recommended to set the JAVA\_HOME
    variable, in order for python to select the correct (newest) java.
    Also, add JAVA\_HOME to your PATH and LD\_LIBRARY\_PATH variable.
-   Java is not downloaded or installed automatically. Please download
    and unpack it yourself, and adjust your JAVA\_HOME
    variable accordingly.

