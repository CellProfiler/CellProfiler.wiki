# CellProfiler 4

CellProfiler 4 should be pip installable in python 3.8+ by simply using `pip install cellprofiler`.  Note that you should first have a Java or OpenJDK JDK (8+) installed, and set the JAVA_HOME environment variable to point at it; consult your platform's instructions for how to do this.

# Previous versions

#### _The instructions below apply to CellProfiler 3.1.9 and earlier versions. Please check out the [image.sc](https://forum.image.sc/) forum or our Github issues (and [submit new issues as needed](https://github.com/CellProfiler/CellProfiler/wiki/Issues)) if these instructions fail to work for you._


## General Linux Installation (preferred)

To simplify CellProfiler installation on Linux, the generic, standardized installation instructions are based on Conda. Please follow the instructions for [Conda-Installation](Conda-Installation) of CellProfiler. This should be **preferred** over the distribution-specific instructions below because it achieves a uniform environment that is easier to maintain, keep up to date and debug in case of problems.

## CellProfiler for Batch processing

There is a discussion in the forum about [using CP2.0 for batch processing](http://forum.cellprofiler.org/t/cell-profiler-on-cluster-batch-processing-problems/1914), from where much of the following section originates. A similar approach using pip/virtualenv is probably the easiest way to get many of the required python libraries.

Note that with CellProfiler 2 and newer, there is no need for a separate _CPCluster_ module anymore. See the command line options for CellProfiler.py to invoke it in (headless) batch mode for cluster operation.

## Distribution-Specific Installation (likely deprecated)

### CentOS 6
- Install the Java Development Kit (JDK)
- Install Python
- Install Cython, matplotlib, NumPy, and SciPy with pip
- Clone the CellProfiler repository
- Run `pip install -e .` from the CellProfiler directory

### Ubuntu 16.04 LTS
https://github.com/CellProfiler/CellProfiler/wiki/Source-installation-(Ubuntu-16.04-LTS)

### Ubuntu 14.04 LTS
https://github.com/CellProfiler/CellProfiler/wiki/Source-Installation-(Ubuntu-14.04-LTS)

### Ubuntu 9.10
https://github.com/CellProfiler/CellProfiler/wiki/Source-Installation-(Ubuntu-9.10)

## Manual Installation (likely deprecated)

CellProfiler 2 or newer requires that you install the following prerequisites:

1.  [MatplotLib](http://matplotlib.sourceforge.net/): A Python plotting library for Numpy.
2.  [WxPython](http://www.wxpython.org/): A wrapper for the cross-platform GUI API wxWidgets (which is written in C++) for Python
3.  [Java Development Kit](http://www.oracle.com/technetwork/java/javase/downloads/index.html)
4.  [Cython](http://cython.org/): Generates C extensions to Python.
5.  [MySQLdb](http://mysql-python.sourceforge.net/MySQLdb.html): A Python interface to MySQL
6.  [NumPy](http://www.numpy.org/): A Python extension which provides convenient and fast N-dimensional array manipulation. **Important note:** You will need to download the NumPy MKL version of the package for compatibility with Scipy.
7.  [SciPy](http://www.scipy.org/): A library of algorithms and mathematical tools for Python; depends on Numpy.
8.  [ZMQ](http://zeromq.github.io/pyzmq/) Inter-process communication for multiprocessing mode.
9.  [H5py](http://www.h5py.org/): For reading and writing HDF5 files