# CellProfiler 4

CellProfiler 4 should be pip installable in python 3.8+ by simply using `pip install cellprofiler`, when a number of prerequisite packages are installed. Prerequisites are:
 - The basic development packages installed, typically from a base package like `build-essential`, including `make` and `gcc`,
 - A Java or OpenJDK JDK (8+) package installed, and the JAVA_HOME environment variable to point to it,
 - A recent Python 3 with `pip` and `numpy`,
 - A MySQL or MariaDB client development environment, and
 - A GTK3+ development environment

More details can be found on the individual platform installation pages like https://github.com/CellProfiler/CellProfiler/wiki/Ubuntu-20.04.

# Previous versions

#### _The instructions below apply to CellProfiler 3.1.9 and earlier versions. Please check out the [image.sc](https://forum.image.sc/) forum or our Github issues (and [submit new issues as needed](https://github.com/CellProfiler/CellProfiler/wiki/Issues)) if these instructions fail to work for you._

## General Linux Installation

To simplify CellProfiler installation on Linux, the generic, standardized installation instructions are based on Conda. Please follow the instructions for [Conda-Installation](Conda-Installation) of CellProfiler. This should be **preferred** over the distribution-specific instructions below because it achieves a uniform environment that is easier to maintain, keep up to date and debug in case of problems.

## CellProfiler for Batch processing

There is a discussion in the forum about [using CP2.0 for batch processing](http://forum.cellprofiler.org/t/cell-profiler-on-cluster-batch-processing-problems/1914), from where much of the following section originates. A similar approach using pip/virtualenv is probably the easiest way to get many of the required python libraries.

Note that with CellProfiler 2 and newer, there is no need for a separate _CPCluster_ module anymore. See the command line options for CellProfiler.py to invoke it in (headless) batch mode for cluster operation.
