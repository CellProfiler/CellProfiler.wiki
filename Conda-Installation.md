# Introduction to Conda
[Conda](http://conda.pydata.org/docs/) is a package manager that can simplify and self-document the installation of python software from source. Conda also manages programming environments in a manner similar to [virtualenv](https://virtualenv.pypa.io/en/stable/). These environments organize a collection of packages for a particular programming purpose, e.g. running CellProfiler from source, and isolates them from other Conda environments. This isolation prevents conflict between packages with the same name, which is common when working with different versions of the same package. For instance, environments can be created for the branches of CellProfiler, so these branches of CellProfiler will run independently of each other just like how git keeps the code branches separated for writing code.

# Installation
## Windows

Install the following:
* [Microsoft Visual C++ Compiler for Python 2.7](http://aka.ms/vcpython27)
    *  A compiler and set of system headers necessary for producing binary wheels for Python 2.7 packages. Conda is cross-platform in part through the use of [Python wheels](https://packaging.python.org/installing/#source-distributions-vs-wheels).
* [Git](https://git-scm.com/download)
    * The magic behind [GitHub](https://github.com/open-source), which hosts many open-source projects including CellProfiler.
* [Miniconda](http://conda.pydata.org/miniconda.html)
    * The minimum set of tools needed to use the Conda package manager. It includes Conda in the installation.

# Environment Files
These files describe a coding environment in YAML. Here is an example of an environment that is for running the CellProfiler master branch:

    # run: conda env create -f environment.yml
    name: cellprofiler
    # in order of priority: lowest (top) to highest (bottom)
    channels:
      - bioconda
      - cyclus # java-jdk for windows
      - conda-forge # libxml2 for windows
    dependencies:
      - python=2.7
      - matplotlib
      - wxpython
      - lxml
      - libxml2
      - libxslt
      - cython
      - mysql-python
      - numpy
      - scipy
      - pyzmq
      - h5py
      - java-jdk
      - pillow
      - javabridge
      - pip
      - pip:
        - python-bioformats
        - centrosome
        - prokaryote
        - "--editable=git+https://github.com/CellProfiler/CellProfiler.git@master#egg=cellprofiler"

